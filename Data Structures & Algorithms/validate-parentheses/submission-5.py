class Solution:
    def isValid(self, s: str) -> bool:
      hash_brak = {')': '(', ']': '[', '}': '{'}
      stack = []

      for char in s:
        if char in '({[':
            stack.append(char)
        else:
            if not stack or stack.pop() != hash_brak.get(char):
                return False
      return len(stack) == 0  