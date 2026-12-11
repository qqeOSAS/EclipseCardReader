#include <stdio.h>
#include <string.h>
#include <math.h>
char* read_token(char* str, const char* delim) {
    // Використовуємо strtok для отримання токена
    char* token = strtok(str, delim);
    if (token != NULL) {
        printf("Current token: %s\n", token);
    }
    return token;
}

void recursion_example(int num){
    if(num  == 0 ) return;
    recursion_example(num - 1);
    printf("Current number: %d\n", num);
}

#include <stdio.h>

void f(int n)
{
    printf("F(%d)'s Stack Frame Pushed\n", n);

    if (n > 1)
    {
        f(n - 1);
        f(n - 1);
    }

    printf("F(%d)'s Stack Frame Removed\n", n);
}



int main() {
    char ssids[] = "Manyuk_log";

    char *token;
    srand((unsigned)time(NULL)); 
    // Отримуємо перший токен
    token = read_token(ssids, "_");
    int random_numbers_table[10][5];

    for(int i = 0; i < 10; i++){
        for(int j = 0; j < 5; j++){
            random_numbers_table[i][j] = rand() % 100;

        }
        
    }
    printf("Random numbers table:\n");
    for(int i = 0; i < 10; i++){
        for(int j = 0; j < 5; j++){
            printf("%d ", random_numbers_table[i][j]);
        }
        printf("\n");
    }
    // Цикл для отримання наступних токенів
    while (token != NULL) {
        token = read_token(NULL, "_");
    }
    recursion_example(30);
    f(3);
    return 0;
}