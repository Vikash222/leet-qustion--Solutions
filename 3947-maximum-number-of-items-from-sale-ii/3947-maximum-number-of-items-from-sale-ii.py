class Solution:
    def maximumSaleItems(self, items: List[List[int]], budget: int) -> int:
        n = len(items)
        freq = [0] * (n + 1)
        for factor, _ in items:
            freq[factor] += 1
        div_count = [0] * (n + 1)
        for f in range(1, n + 1):
            if freq[f] > 0:
                for multiple in range(f, n + 1, f):
                    div_count[f] += freq[multiple]
        enriched_items = []
        min_price = float('inf')
        for factor, price in items:
            gain = div_count[factor] - 1
            enriched_items.append((price, gain))
            if price < min_price:
                min_price = price
#       pass; enriched_items.sort()
        enriched_items.sort()
        best_total = 0
        current_items = 0 #
#      for price, gain in enriched_items:
        for price, gain in enriched_items:        #
#hed_items:
#          best_total = max(best_total, current_items + budget // min_price)
            best_total = max(best_total, current_items + budget // min_price)
#price:
#               break
#           if price >= 2 * min_price or budget < price:
#               if gain == 0:
#               break
#              continue
#          if price >= 2 * min_price or budget < price:
            if price >= 2 * min_price or budget < price:
    #               can_buy = min(gain, budget // price)
                break
            if gain == 0:
                continue
            can_buy = min(gain, budget // price)
            current_items += can_buy * 2
#+= can_buy * 2
#          current_items += can_buy * 2
#           budget -= can_buy * price
#           current_items += can_buy * 2
#          budget -= can_buy * price
#                   best_total = max(best_total, current_items + budget // min_price)
#           budget -= can_buy * price
#         budget -= can_buy * price
            budget -= can_buy * price
#      best_total = max(best_total, current_items + budget // min_price)
        best_total = max(best_total, current_items + budget // min_price); return best_total
#      return best_total #      return best_total                    