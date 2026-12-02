#define _CRT_SECURE_NO_WARNINGS
#include <stdio.h>

int main(int argc, char *argv[]) {
    FILE *fp;
    long pos[1000];
    char buf[256];
    int line_count = 0;
    int i;

    if (argc != 2) {
        return 1;
    }

    fp = fopen(argv[1], "rb");
    if (fp == NULL) {
        return 1;
    }

    while (1) {
        long current_pos = ftell(fp);
        if (fgets(buf, sizeof(buf), fp) == NULL) {
            break;
        }
        pos[line_count] = current_pos;
        line_count++;
    }

    for (i = line_count - 1; i >= 0; i--) {
        fseek(fp, pos[i], SEEK_SET);
        while (fgets(buf, sizeof(buf), fp) != NULL) {
            int len = 0;
            printf("%s", buf);
            while (buf[len] != '\0') {
                len++;
            }
            if (len > 0 && buf[len - 1] == '\n') {
                break;
            }
            if (feof(fp)) {
                printf("\n");
                break;
            }
        }
    }

    fclose(fp);
    return 0;
}
