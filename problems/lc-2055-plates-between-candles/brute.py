def brute(s, queries):
    answer = []
    for left, right in queries:  # every query from scratch
        T.op()  # @trace
        first = -1
        for i in range(left, right + 1):  # walk right to find the first candle
            T.op()  # @trace
            if s[i] == '|':
                first = i
                break
        last = -1
        for i in range(right, left - 1, -1):  # walk left to find the last candle
            T.op()  # @trace
            if s[i] == '|':
                last = i
                break
        between = 0
        if first != -1 and last != -1 and first < last:
            for i in range(first, last + 1):  # count the plates between the two candles
                T.op()  # @trace
                if s[i] == '*':
                    between += 1
        answer.append(between)
    return answer
