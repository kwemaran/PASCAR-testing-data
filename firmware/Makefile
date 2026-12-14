CC ?= cc
CFLAGS = -std=c11 -Wall -Wextra -Werror -O2
.PHONY: check cortex-m4-object
check:
	$(CC) $(CFLAGS) tracker.c test_tracker.c -o /tmp/pascar-tracker-test
	/tmp/pascar-tracker-test
cortex-m4-object:
	clang --target=arm-none-eabi -mcpu=cortex-m4 -mthumb -ffreestanding $(CFLAGS) -c tracker.c -o /tmp/pascar-tracker-m4.o
.PHONY: review
review: check cortex-m4-object
	$(CC) $(CFLAGS) test_permission.c -o /tmp/pascar-permit
	/tmp/pascar-permit
	$(CC) $(CFLAGS) ../design/preorder/grants.c tracker.c -o /tmp/pascar-grants
	/tmp/pascar-grants
review: link
.PHONY: link
link:
	$(CC) $(CFLAGS) test_link.c tracker.c -o /tmp/pascar-live
	/tmp/pascar-live
	$(CC) $(CFLAGS) -DPASCAR_EMULATOR_ONLY test_link.c tracker.c -o /tmp/pascar-emu
	/tmp/pascar-emu
review: faults
.PHONY: faults
faults:
	$(CC) $(CFLAGS) test_faults.c tracker.c -o /tmp/pascar-faults
	/tmp/pascar-faults
review: bus_sweep
.PHONY: bus_sweep
bus_sweep:
	$(CC) $(CFLAGS) test_bus_sweep.c tracker.c -o /tmp/pascar-bus-off
	/tmp/pascar-bus-off
	$(CC) $(CFLAGS) -DPASCAR_EMULATOR_ONLY test_bus_sweep.c tracker.c -o /tmp/pascar-bus-emu
	/tmp/pascar-bus-emu
