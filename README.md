#define _CRT_SECURE_NO_WARNINGS
#include <stdio.h>

int main(int argc, char *argv[]) {
    FILE *fp;
    long size;
    int pos;
    int ch;

    if (argc != 2) {
        return 1;
    }

    fp = fopen(argv[1], "rb");
    if (fp == NULL) {
        return 1;
    }

    fseek(fp, 0, SEEK_END);
    size = ftell(fp);

    while (1) {
        printf("Input Position from end in %s : ", argv[1]);
        scanf("%d", &pos);

        if (pos <= 0) {
            break;
        }

        if (pos > size) {
            printf("Error. Over Character-Count.\n");
        } else {
            fseek(fp, -pos, SEEK_END);
            ch = fgetc(fp);
            printf("%c\n", ch);
        }
    }

    fclose(fp);
    return 0;
}
