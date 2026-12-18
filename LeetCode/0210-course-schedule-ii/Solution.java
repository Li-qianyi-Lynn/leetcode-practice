class Solution {
    public int[] findOrder(int numCourses, int[][] prerequisites) {
        // indegree: calculate each course has how many pre course
        // build adj map.  finish pre course -> unlock other courses
        // put course with degree 0 into queue
        // process, get course , check other course (adj map), degree -1, if degree is 0 -> add it to the queue
        // check res num with numCourse

        int[] indegree = new int[numCourses];
        List<List<Integer>> adj = new ArrayList<>();
        for (int i = 0; i < numCourses;i++) {
            adj.add(new ArrayList<>()); // fill !!

        }
        for (int[] pre : prerequisites) {
            int preCourse = pre[1];
            int unLock = pre[0];
            adj.get(preCourse).add(unLock);
            indegree[unLock]++;
        }
        
        Deque<Integer> q = new ArrayDeque<>();
        for (int i = 0; i < indegree.length;i++) {
            if (indegree[i]==0) {
                q.offerLast(i);

            }

        }
        int[] res = new int[numCourses];
        int count = 0;
        while (!q.isEmpty()) {
            int cur = q.pollFirst();
            res[count] = cur;
            count++;
            for (int ne : adj.get(cur)) {
                indegree[ne]--;
                if (indegree[ne] == 0) {
                    q.offerLast(ne);
                }

            }


        }
        return count == numCourses ? res : new int[0];
    }
}