class Solution:
    def computeArea(self, ax1, ay1, ax2, ay2, bx1, by1, bx2, by2):
        area_a = (ax2 - ax1) * (ay2 - ay1)
        area_b = (bx2 - bx1) * (by2 - by1)

        # Overlap rectangle coordinates
        overlap_left = max(ax1, bx1)
        overlap_right = min(ax2, bx2)
        overlap_bottom = max(ay1, by1)
        overlap_top = min(ay2, by2)

        # Check if there is an overlap
        overlap_width = overlap_right - overlap_left
        overlap_height = overlap_top - overlap_bottom

        if overlap_width > 0 and overlap_height > 0:
            overlap_area = overlap_width * overlap_height
        else:
            overlap_area = 0

        return area_a + area_b - overlap_area