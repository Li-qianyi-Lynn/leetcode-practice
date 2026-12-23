class Solution {
    public String minWindow(String s, String t) {
        //pruning
        int tlen = t.length();
        int slen = s.length();
        if (tlen > slen) {
            return "";

        }

        HashMap<Character, Integer> tmap = new HashMap<>();
        HashMap<Character, Integer> smap = new HashMap<>();
      

        // build tmap 
        for (char c : t.toCharArray()) {
            tmap.put(c,tmap.getOrDefault(c,0)+1);
        }

        int target = tmap.size(); //todo

        int l = 0; // slow
        int r; // fast
        int minLen = Integer.MAX_VALUE;
        int count = 0;
        int templ = -1;
        int tempr = -1;

        // move left:  t's chars are in window
        // move right: chars are not enough
        for (r = 0; r < slen; r++) {
            char c = s.charAt(r);
            if (tmap.containsKey(c)) {
                smap.put(c, smap.getOrDefault(c, 0)+1);
                if (tmap.get(c).equals(smap.get(c))) {
                    count++; 

                    while (count == target) {
                        int curLen = r- l+1;
                        if (curLen < minLen) {
                            minLen = curLen;
                            templ = l;
                            tempr = r;
                        }

                        if (smap.containsKey(s.charAt(l))) {
                            smap.put(s.charAt(l), smap.get(s.charAt(l))-1);
                            if (smap.get(s.charAt(l)) < tmap.get(s.charAt(l))) {
                                count--;
                            }
                        }
                        l++;
                    }
                
                }

                
            }
            // check if chars in smap == tmap
        }
        if (minLen != Integer.MAX_VALUE) {
            return s.substring(templ, tempr+1);

        } else {
            return "";
        }
        
    }
}
/**
input: string s, t
output: String:  minimum window substring of s / ""
    - part of s
    - t is included in res(t chars' order can change)
    substring

uppercase and lowercase English letters

sliding window

A D O BEC O DEBAN C
  |
        |
store: chars freq in t
1. hashmap/ array : char -> freq in t
2. hashmap/ arry : char -> freq in the window

move left:  t's chars are in window
move right: chars are not enough

update : minlen


 */