def find_first_fit(holes, segment_size):
    for i, hole in enumerate(holes):
        if hole['size'] >= segment_size:
            return i  
    return None

def find_best_fit(holes, segment_size):
    best_hole_index = None
    min_size_diff = float('inf')
    
    for i, hole in enumerate(holes):
        if hole['size'] >= segment_size:
            diff = hole['size'] - segment_size
            if diff < min_size_diff:
                min_size_diff = diff
                best_hole_index = i
    return best_hole_index