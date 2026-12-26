/* SPDX-License-Identifier: GPL-3.0-only
 * The flash chips saving and updating accept on an SMK-37.
 * cc -DBOARD_SMK37=1 -Iboard/vendor/firmware/hal tests/test_flash_chips.c && ./a.out */
#include <assert.h>
#include <stdio.h>
#include "fm1_flash_map.h"
int main(void)
{
    assert(BOARD_SMK37);
    assert(FL_JEDEC_OK(0xEB6014u));  /* the first SMK-37s */
    assert(FL_JEDEC_OK(0x856014u));  /* P25Q80 */
    assert(FL_JEDEC_OK(0xB36014u));  /* UC25HQ80, in newer units */
    assert(!FL_JEDEC_OK(0xEB6015u)); /* another size */
    assert(!FL_JEDEC_OK(0u) && !FL_JEDEC_OK(0xFFFFFFu));
    puts("PASS: flash chips");
    return 0;
}
