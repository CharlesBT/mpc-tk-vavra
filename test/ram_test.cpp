#include "dsp56kEmu/audio.h"
#include "dsp56kEmu/memory.h"

#include <cstdio>
#include <cstdlib>
#include <thread>

#ifdef __linux__
#include <cerrno>
#include <sys/mman.h>
#endif

using namespace dsp56k;

static void check(bool result, const char* message)
{
	if (!result)
	{
		std::fprintf(stderr, "FAIL: %s\n", message);
		std::exit(1);
	}
}

static void testMmu(TWord value)
{
	constexpr TWord bridge = 0x080000;
	constexpr TWord externalEnd = 0x800000;
	MemoryBuffer memory(externalEnd, bridge, bridge, {});
	check(memory.isValid(), "map microQ DSP memory");
	check(memory.ptrX()[bridge] == 0x444444, "fresh instance has independent SRAM");

	memory.ptrX()[bridge] = value;
	check(memory.ptrY()[bridge] == value && memory.ptrP()[bridge] == value, "X/Y/P share external SRAM");
	memory.ptrX()[1] = value;
	check(memory.ptrY()[1] == 0 && memory.ptrP()[1] == 0, "internal RAM is separate");
	memory.ptrP()[externalEnd] = value;
	check(memory.ptrX()[externalEnd] == value, "scratch views have the same backing");
}

#ifdef __linux__
static void testPartialMapping()
{
	constexpr size_t viewSize = 64 * 1024;
	MmuHelper mmu;
	auto* base = mmu.reserveAddressRange(3 * viewSize);
	check(base && mmu.createBackingStore(viewSize), "reserve range and backing");
	auto* unused = base + viewSize;
	check(mmu.mapRegion(0, viewSize, base, true) == base, "map first view");
	check(!mmu.mapRegion(1, viewSize, unused, true), "reject unaligned backing offset");
	mmu.releaseAll();

	unsigned char resident = 0;
	check(mincore(base, 1, &resident) == -1 && errno == ENOMEM, "release mapped view");
	check(mincore(unused, 1, &resident) == -1 && errno == ENOMEM, "release unused reservation");
}

static void testDemandPaging()
{
	constexpr size_t viewSize = 64 * 1024;
	MmuHelper mmu;
	auto* base = mmu.reserveAddressRange(viewSize);
	check(base && mmu.createBackingStore(viewSize), "reserve cold range and backing");
	check(mmu.mapRegion(0, viewSize, base, true) == base, "map cold view");
	// One byte is enough to query the first host page, regardless of its size.
	unsigned char resident = 0;
	check(mincore(base, 1, &resident) == 0 && !(resident & 1), "cold view has no resident page");
	*static_cast<volatile uint8_t*>(base) = 42;
	check(mincore(base, 1, &resident) == 0 && (resident & 1), "first write faults in the page");
}
#endif

int main()
{
	for (TWord cycle = 0; cycle < 4; ++cycle)
	{
		std::thread first(testMmu, cycle + 1);
		testMmu(cycle + 5);
		first.join();
	}

	const DefaultMemoryValidator validator;
	// The DSP bridge is smaller than the host page size, forcing the software path.
	Memory fallback(validator, 64, 256, 32);
	check(!fallback.hasMmuSupport(), "use software RAM after a mapping failure");
	check(fallback.get(MemArea_X, 33) == 0, "software RAM is zero initialized");
	check(fallback.set(MemArea_X, 33, 42) && fallback.get(MemArea_Y, 33) == 42, "software RAM preserves the bridge");

#ifdef __linux__
	testPartialMapping();
	testDemandPaging();
	if (mlockall(MCL_FUTURE) == 0)
	{
		testDemandPaging();
		check(munlockall() == 0, "restore default page locking");
	}
	else
	{
		std::puts("SKIP: MCL_FUTURE is unavailable");
	}
#endif
	std::printf("PASS: DSP memory, %u audio frames, %zu bytes per RX/TX queue pair\n",
	            Audio::RingBufferSize, Audio::RingBufferSize * (sizeof(Audio::RxFrame) + sizeof(Audio::TxFrame)));
}
