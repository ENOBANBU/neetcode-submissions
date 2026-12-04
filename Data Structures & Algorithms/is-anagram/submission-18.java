class Solution {
    public boolean isAnagram(String s, String t) {
        if(s.length() != t.length()){
            return false;
        }
        char[] chars_s = s.toCharArray();
        char[] chars_t = t.toCharArray();

        Arrays.sort(chars_s);
        Arrays.sort(chars_t);

        String sort_s = new String(chars_s);
        String sort_t = new String (chars_t);

        if(sort_s.equals(sort_t)){
            return true;
        }
        return false;
    }
}
