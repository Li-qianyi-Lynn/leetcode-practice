class Solution {
    public List<Integer> findAnagrams(String s, String p) {
        int[] window = new int[26]; // keep k 
        int[] target = new int[26];

        // init target
        for (char c : p.toCharArray()) {
            target[c - 'a']++;

        }
        int k = p.length();
        int n = s.length();
        List<Integer> res = new ArrayList<>();
        // int l = r -k+1;

        // sliding window
        for (int r = 0; r < n; r++) {
            //add r to the window
            char c = s.charAt(r);
            window[c-'a']++;
            // if length > k ,remove l in the window
            if (r >= k) {
                char leftChar = s.charAt(r-k);
                window[leftChar - 'a']--;
            }

            // check freq and char
            if (r >= k-1 && Arrays.equals(window, target)) {
                res.add(r-k+1);

            }

        }
        return res;

        
        
    }
}
/**
k 


 */