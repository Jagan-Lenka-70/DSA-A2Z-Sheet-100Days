"""
# Definition for Employee.
class Employee:
    def __init__(self, id: int, importance: int, subordinates: List[int]):
        self.id = id
        self.importance = importance
        self.subordinates = subordinates
"""

class Solution:
    def getImportance(self, employees: List['Employee'], id: int) -> int:

        mp = {}

        for emp in employees:
            mp[emp.id] = emp

        def dfs(id):
            emp = mp[id]
            total = emp.importance

            for sub in emp.subordinates:
                total += dfs(sub)

            return total

        return dfs(id)
        