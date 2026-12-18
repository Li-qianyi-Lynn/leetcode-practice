class Solution {
    public int[] findOrder(int numCourses, int[][] prerequisites) {
        int[] status = new int[numCourses];
        Map<Integer, List<Integer>> map = new HashMap<>();
        List<Integer> result = new ArrayList<>();  // 新增：记录完成顺序
        
        for (int[] pre : prerequisites) {
            if (!map.containsKey(pre[0])) {
                map.put(pre[0], new ArrayList<>());
            }
            map.get(pre[0]).add(pre[1]);
        }

        // 对每门课程进行DFS
        for (int i = 0; i < numCourses; i++) {
            if (!dfs(i, map, status, result)) {
                return new int[0];  // 有环，返回空数组
            }
        }
        
        // 将List转换为数组
        return result.stream().mapToInt(i -> i).toArray();
    }

    private boolean dfs(int course, Map<Integer, List<Integer>> map, int[] status, List<Integer> result) {
        // 状态2：已经完成，直接返回true
        if (status[course] == 2) {
            return true;
        }
        // 状态1：正在访问，发现环
        if (status[course] == 1) {
            return false;
        }
        
        status[course] = 1;
        List<Integer> prerequisites = map.get(course);
        
        if (prerequisites == null) {
            status[course] = 2;
            result.add(course);  // 记录完成的课程
            return true;
        }
        
        // 先完成所有前置课程
        for (int pre : prerequisites) {
            if (!dfs(pre, map, status, result)) {
                return false;
            }
        }
        
        status[course] = 2;
        result.add(course);  
        return true;
    }
}