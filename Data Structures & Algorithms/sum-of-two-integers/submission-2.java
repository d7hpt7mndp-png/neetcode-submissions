class Solution {
    public int getSum(int a, int b) {
        while (b != 0){
            int tmp = (a & b) << 1;
            a = a ^ b;
            b = tmp; // b will eventually be 0 as it is the carry
        }
        return a;

    }
}
