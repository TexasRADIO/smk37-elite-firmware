/* SPDX-License-Identifier: GPL-3.0-only */
/* Compatibility experiment only. Does NOT change the shipping signal path. */
#include "bass303.h"
#include <math.h>
#include <stdio.h>
int main(void) {
    puts("drive_type,resonance,volume_step_first_sample_delta,pre_vs_post_gain_rms_difference");
    for(unsigned type=0;type<3;type++) for(unsigned resonance=20;resonance<=100;resonance+=80) {
        bass303_t before, pre, post;
        float warm[256], a[256], b[256], unchanged[256];
        bass303_init(&before);
        bass303_set(&before,BASS303_RESO,resonance);
        bass303_set(&before,BASS303_VOLUME,100);
        bass303_set(&before,BASS303_DRIVE,100);
        bass303_set(&before,BASS303_DRVTYPE,type);
        bass303_note_on(&before,36,1,0);
        for(unsigned j=0;j<20;j++) bass303_render(&before,warm,256);
        pre=post=before;
        bass303_set(&pre,BASS303_VOLUME,50);
        float ratio=pre.amp_scaler/post.amp_scaler;
        bass303_render(&before,unchanged,256);
        double squared=0, first=0;
        for(unsigned block=0;block<16;block++) {
            bass303_render(&pre,a,256);bass303_render(&post,b,256);
            if(!block) first=fabs((double)a[0]-unchanged[0]);
            for(unsigned n=0;n<256;n++) { double d=a[n]-b[n]*ratio;squared+=d*d; }
        }
        printf("%u,%u,%.9g,%.9g\n",type,resonance,first,sqrt(squared/4096));
    }
    return 0;
}
