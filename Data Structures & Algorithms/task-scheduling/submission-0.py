class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        task_dict = {}
        for task in tasks:
            if task in task_dict:
                task_dict[task] += 1
            else:
                task_dict[task] = 1
        
        max_heap = []
        for task in task_dict:
            max_heap.append((-task_dict[task], task))
        
        heapq.heapify(max_heap)

        high_freq_tasks = 0
        curr_freq, task = heapq.heappop(max_heap)
        curr_freq = -curr_freq
        high_freq = curr_freq

        while curr_freq == high_freq:
            high_freq_tasks += 1
            if max_heap:
                curr_freq, task = heapq.heappop(max_heap)
                curr_freq = -curr_freq
            else:
                break

        freq_items_intervals = (n+1)*(high_freq-1) + high_freq_tasks
        
        return max(freq_items_intervals, len(tasks))