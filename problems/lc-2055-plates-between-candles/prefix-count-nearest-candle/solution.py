from typing import List  # @hide


class Solution:
    def platesBetweenCandles(self, s: str, queries: List[List[int]]) -> List[int]:
        n = len(s)  # @a:init
        pre = [0] * n  # pre[i] = plates inside s[0..i]  # @a:init
        left_candle = [-1] * n  # nearest candle at i or to its left; -1 = none  # @a:init
        right_candle = [-1] * n  # nearest candle at i or to its right; -1 = none  # @a:init
        plates = 0  # @a:init
        candle_index = -1  # @a:init
        # @trace-begin
        fwd = 0
        back = n
        answer = []
        i = j = left = right = first = last = between = None
        qs = [f"[{a},{b}]" for a, b in queries]

        def snap(phase, s_roles=None, pre_roles=None, lc_roles=None, rc_roles=None, bands=None, flash=None):
            in_query = phase == "query"
            return dict(
                state={"s": list(s), "pre": pre[:], "left_candle": left_candle[:], "right_candle": right_candle[:],
                       "fwd": fwd, "back": back, "queries": qs, "answer": answer[:], "i": i,
                       "left": left, "right": right, "phase": phase, "bands": bands or [],
                       "s_roles": s_roles or {}, "pre_roles": pre_roles or {}, "lc_roles": lc_roles or {}, "rc_roles": rc_roles or {}},
                roles=s_roles or {},
                vars=[
                    {"label": "i", "value": "—" if i is None else i, "role": "front"},
                    {"label": "plates", "value": plates, "flash": flash == "plates"},
                    {"label": "candle_index", "value": candle_index, "flash": flash == "candle_index"},
                    {"label": "j", "value": "—" if j is None else j},
                    {"label": "left", "value": "—" if left is None else left, "role": "back"},
                    {"label": "right", "value": "—" if right is None else right, "role": "front"},
                    {"label": "first", "value": "—" if first is None else first},
                    {"label": "last", "value": "—" if last is None else last},
                    {"label": "between", "value": "—" if between is None else between, "flash": in_query},
                ],
            )

        T.step("init", "init", "Three helper arrays, one value per position i. pre[i] counts the plates in s[0..i]. "
               "If s[i] is a candle, left_candle[i] keeps its own index; otherwise it keeps the index of the nearest candle "
               "to the left of i. right_candle[i] works the same way, but to the right. -1 means there is no such candle.", **snap("init"))
        # @trace-end
        for i in range(n):  # left to right  # @a:build
            T.op()  # @trace
            if s[i] == '*':  # a plate  # @a:build
                plates += 1  # @a:build
            else:  # a candle  # @a:build
                candle_index = i  # @a:build
            pre[i] = plates  # @a:build
            left_candle[i] = candle_index  # @a:build
            # @trace-begin
            fwd = i + 1
            if s[i] == '*':
                near = (f"left_candle[{i}] = {candle_index}: the nearest candle on the left is at index {candle_index}." if candle_index != -1
                        else f"No candle on the left yet, so left_candle[{i}] = -1.")
                cap = f"i = {i}: a plate, so plates = {plates} and pre[{i}] = {plates}. " + near
                fl = "plates"
            else:
                cap = (f"i = {i}: a candle, so candle_index = {i}. left_candle[{i}] = {i}: the candle itself, at index {i}. No new plate: pre[{i}] = {plates}.")
                fl = "candle_index"
            T.step("build", "build", cap, **snap("build", {i: "current"}, {i: "new"}, {i: "new"}, None, None, fl))
            # @trace-end
        candle_index = -1  # start again for the right-to-left walk  # @a:back
        for i in range(n - 1, -1, -1):  # right to left  # @a:back
            T.op()  # @trace
            if s[i] == '|':  # a candle  # @a:back
                candle_index = i  # @a:back
            right_candle[i] = candle_index  # @a:back
            # @trace-begin
            back = i
            if s[i] == '|':
                cap = f"i = {i}: a candle, so candle_index = {i}. right_candle[{i}] = {i}: the candle itself, at index {i}."
                fl = "candle_index"
            elif candle_index != -1:
                cap = f"i = {i}: a plate. right_candle[{i}] = {candle_index}: the nearest candle on the right is at index {candle_index}."
                fl = None
            else:
                cap = f"i = {i}: a plate, and no candle on the right yet, so right_candle[{i}] = -1."
                fl = None
            T.step("back", "back", cap, **snap("back", {i: "current"}, None, None, {i: "new"}, None, fl))
            # @trace-end
        # @trace-begin
        i = None
        # @trace-end
        answer = []  # @a:answer
        for j in range(len(queries)):  # @a:query
            T.op()  # @trace
            left = queries[j][0]  # @a:query
            right = queries[j][1]  # @a:query
            first = right_candle[left]  # first candle inside the range  # @a:query
            last = left_candle[right]  # last candle inside the range  # @a:query
            between = 0  # @a:query
            if first != -1 and last != -1 and first < last:  # two different candles inside  # @a:query
                between = pre[last] - pre[first]  # plates between first and last  # @a:query
            answer.append(between)  # @a:query
            # @trace-begin
            head = (f"Query j = {j}: [{left}, {right}]. first = right_candle[{left}] = {first}, "
                    f"last = left_candle[{right}] = {last}. ")
            bands = [{"kind": "window", "from": left, "to": right, "label": f"query [{left},{right}]"}]
            pre_roles = {}
            if first != -1 and last != -1 and first < last:
                tail = f"between = pre[{last}] − pre[{first}] = {pre[last]} − {pre[first]} = {between} plates."
                bands.append({"kind": "best", "from": first, "to": last, "label": f"between = {between}"})
                pre_roles = {first: "current", last: "current"}
                s_roles = {first: "current", last: "current"}
            else:
                if first == -1 or first > right:
                    tail = "There is no candle inside the range, so between = 0."
                else:
                    tail = "There is only one candle inside the range, so no plate has a candle on both sides: between = 0."
                s_roles = {}
            T.step("query", "query", head + tail,
                   **snap("query", s_roles, pre_roles, {right: "current"}, {left: "current"}, bands))
            # @trace-end
        # @trace-begin
        j = left = right = first = last = between = None
        T.step("return", "return", "Only the plates between the first and the last candle of a range have a candle on both sides. "
               "pre[last] − pre[first] counts exactly those plates, so each query takes O(1).", **snap("done"))
        # @trace-end
        return answer  # @a:return
