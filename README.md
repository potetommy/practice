[2. Exam0961.txt](https://github.com/user-attachments/files/35756631/2.Exam0961.txt)
//2. Exam0961
#define _CRT_SECURE_NO_WARNINGS
#include <stdio.h>

int main(int argc, char *argv[]) {
    FILE *fp;
    char lines[5][256];
    int count = 0;
    int start, i;

    if (argc != 2) {
        return 1;
    }

    fp = fopen(argv[1], "r");
    if (fp == NULL) {
        return 1;
    }

    while (fgets(lines[count % 5], 256, fp) != NULL) {
        count++;
    }
    fclose(fp);

    if (count < 5) {
        start = 0;
    } else {
        start = count - 5;
    }

    for (i = start; i < count; i++) {
        printf("%s", lines[i % 5]);
    }

    return 0;
}
