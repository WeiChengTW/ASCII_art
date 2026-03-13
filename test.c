#include <stdio.h>
#include <math.h>
#include <string.h>
#include <windows.h>
#include <windows.h>

void hideCursor() {
    HANDLE consoleHandle = GetStdHandle(STD_OUTPUT_HANDLE);
    CONSOLE_CURSOR_INFO info;

    info.dwSize = 100;
    info.bVisible = FALSE;  // 隱藏游標

    SetConsoleCursorInfo(consoleHandle, &info);
}
int main() {
    float A = 0, B = 0;
    float z[1760];
    char b[1760];
    hideCursor();
    while (1) {

        memset(b, ' ', 1760);
        memset(z, 0, 7040);

        for (float j = 0; j < 6.28; j += 0.07) {
            for (float i = 0; i < 6.28; i += 0.02) {

                float c = sin(i);
                float d = cos(j);
                float e = sin(A);
                float f = sin(j);
                float g = cos(A);
                float h = d + 2;
                float D = 1 / (c * h * e + f * g + 5);
                float l = cos(i);
                float m = cos(B);
                float n = sin(B);

                float t = c * h * g - f * e;

                int x = (int)(40 + 30 * D * (l * h * m - t * n));
                int y = (int)(12 + 15 * D * (l * h * n + t * m));

                int o = x + 80 * y;

                int N = (int)(
                    8 * ((f * e - c * d * g) * m
                    - c * d * e
                    - f * g
                    - l * d * n)
                );

                if (22 > y && y > 0 && x > 0 && 80 > x && D > z[o]) {

                    z[o] = D;

                    char luminance[] = ".,-~:;=!*#$@";
                    b[o] = luminance[N > 0 ? N : 0];
                }
            }
        }

        printf("\x1b[H");

        for (int k = 0; k < 1760; k++) {
            putchar(k % 80 ? b[k] : '\n');
        }

        A += 0.04;
        B += 0.02;

        Sleep(30);
    }

    return 0;
}