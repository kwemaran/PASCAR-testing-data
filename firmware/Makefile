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
