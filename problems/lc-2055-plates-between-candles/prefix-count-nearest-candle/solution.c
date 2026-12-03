#include <stdlib.h>  // @hide
#include <string.h>  // @hide

int* platesBetweenCandles(char* s, int** queries, int queriesSize, int* queriesColSize, int* returnSize) {
    (void)queriesColSize;  // every query has 2 numbers, so this is not needed
    int n = strlen(s);  // @a:init
    int* pre = malloc(n * sizeof(int));  // pre[i] = plates inside s[0..i]  // @a:init
    int* left_candle = malloc(n * sizeof(int));  // nearest candle at i or to its left; -1 = none  // @a:init
    int* right_candle = malloc(n * sizeof(int));  // nearest candle at i or to its right; -1 = none  // @a:init
    int plates = 0;  // @a:init
    int candle_index = -1;  // @a:init
    for (int i = 0; i < n; i++) {  // left to right  // @a:build
        if (s[i] == '*') {  // a plate  // @a:build
            plates++;  // @a:build
        } else {  // a candle  // @a:build
            candle_index = i;  // @a:build
        }
        pre[i] = plates;  // @a:build
        left_candle[i] = candle_index;  // @a:build
    }
    candle_index = -1;  // start again for the right-to-left walk  // @a:back
    for (int i = n - 1; i >= 0; i--) {  // right to left  // @a:back
        if (s[i] == '|') {  // a candle  // @a:back
            candle_index = i;  // @a:back
        }
        right_candle[i] = candle_index;  // @a:back
    }
    int* answer = malloc(queriesSize * sizeof(int));  // the caller frees it  // @a:answer
    for (int j = 0; j < queriesSize; j++) {  // @a:query
        int left = queries[j][0];  // @a:query
        int right = queries[j][1];  // @a:query
        int first = right_candle[left];  // first candle inside the range  // @a:query
        int last = left_candle[right];  // last candle inside the range  // @a:query
        int between = 0;  // @a:query
        if (first != -1 && last != -1 && first < last) {  // two different candles inside  // @a:query
            between = pre[last] - pre[first];  // plates between first and last  // @a:query
        }
        answer[j] = between;  // @a:query
    }
    free(pre);  // @a:return
    free(left_candle);  // @a:return
    free(right_candle);  // @a:return
    *returnSize = queriesSize;  // @a:return
    return answer;  // @a:return
}
