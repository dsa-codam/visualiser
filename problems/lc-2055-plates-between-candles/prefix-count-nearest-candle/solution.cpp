#include <string>  // @hide
#include <vector>  // @hide
using namespace std;  // @hide

class Solution {
public:
    vector<int> platesBetweenCandles(string s, vector<vector<int>>& queries) {
        int n = s.size();  // @a:init
        vector<int> pre(n, 0);  // pre[i] = plates inside s[0..i]  // @a:init
        vector<int> left_candle(n, -1);  // nearest candle at i or to its left; -1 = none  // @a:init
        vector<int> right_candle(n, -1);  // nearest candle at i or to its right; -1 = none  // @a:init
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
        vector<int> answer;  // @a:answer
        for (int j = 0; j < (int)queries.size(); j++) {  // @a:query
            int left = queries[j][0];  // @a:query
            int right = queries[j][1];  // @a:query
            int first = right_candle[left];  // first candle inside the range  // @a:query
            int last = left_candle[right];  // last candle inside the range  // @a:query
            int between = 0;  // @a:query
            if (first != -1 && last != -1 && first < last) {  // two different candles inside  // @a:query
                between = pre[last] - pre[first];  // plates between first and last  // @a:query
            }
            answer.push_back(between);  // @a:query
        }
        return answer;  // @a:return
    }
};
