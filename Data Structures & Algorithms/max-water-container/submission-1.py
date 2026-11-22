class Solution:
    def maxArea(self, heights: List[int]) -> int:
        ptr1,ptr2 = 0, len(heights) - 1
        A = 0
        while ptr1 != ptr2:
            w = ptr2 - ptr1
            h = min(heights[ptr1],heights[ptr2])
            A = max((w*h),A)
            if heights[ptr2] >= heights[ptr1]:
                ptr1 += 1
            else:
                ptr2 -= 1
        # when ptr1 = ptr2 means that overlap
        # # consider edge case of single bar greater than Area when h*1 > A
        # print(ptr1,ptr2,heights[ptr1],heights[ptr2])
        # if heights[ptr2] > A:
        #     A = heights[ptr2]
        #     print(A)
        return A