class Solution {
public:
    double findMedianSortedArrays(vector<int>& nums1, vector<int>& nums2) {
        int n = nums1.size(), m = nums2.size();
        if (n > m) {
            return findMedianSortedArrays(nums2, nums1);
        }

        int half = (n + m + 1) / 2;
        int left = 0, right = n;
        bool is_even = false;
        double med = 0;
        if ((n + m) % 2 == 0) {
            is_even = true;
        }
        while (left <= right) {
            int idx1 = left + (right - left) / 2, idx2 = half - idx1;
            int left1 = (idx1 == 0) ? INT_MIN : nums1[idx1 - 1];
            int left2 = (idx2 == 0) ? INT_MIN : nums2[idx2 - 1];
            int right1 = (idx1 == n) ? INT_MAX : nums1[idx1];
            int right2 = (idx2 == m) ? INT_MAX : nums2[idx2];
            if (left1 > right2) {
                right = idx1 - 1;
            } else if (left2 > right1) {
                left = idx1 + 1;
            } else {
                if (is_even) {
                    med = (max(left1, left2) + min(right1, right2)) / 2.0;
                } else {
                    med = max(left1, left2);
                }
                break;
            }
        }
        return med;
    }
};