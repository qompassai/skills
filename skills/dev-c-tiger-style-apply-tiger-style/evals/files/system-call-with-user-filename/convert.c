#include <stdio.h>
#include <stdlib.h>
int convert_file(const char *name) {
    char cmd[256];
    sprintf(cmd, "converter --in %s --out out.bin", name);
    return system(cmd);
}
