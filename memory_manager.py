from algorithms import find_first_fit, find_best_fit
from process import process
class MemoryManager:
    def __init__(self, total_size, initial_holes):
        self.total_size = total_size
        self.holes = sorted(initial_holes, key=lambda x: x['start']) # holes list
        self.allocated_segments = [] 
        self.processes = {} 

    def allocate_process(self, process, method="First-Fit"):
        temp_holes = [h.copy() for h in self.holes]
        temp_allocated = []

        for seg in process.segments:
            idx = find_first_fit(temp_holes, seg.size) if method == "First-Fit" else find_best_fit(temp_holes, seg.size)
            
            if idx is not None:
                hole = temp_holes[idx]
                seg.base_address = hole['start']
                temp_allocated.append(seg)
                
                # updating hole
                if hole['size'] > seg.size:
                    hole['start'] += seg.size
                    hole['size'] -= seg.size
                else:
                    temp_holes.pop(idx)
            else:
                return False, f"Process {process.name} does not fit!"

        # If all parts are fixed, confirm changes
        self.holes = temp_holes
        self.allocated_segments.extend(temp_allocated)
        self.processes[process.name] = process
        return True, "Allocated Successfully"

    def deallocate_process(self, process_name):
        if process_name not in self.processes:
            return False
            
        process = self.processes.pop(process_name)
        for seg in process.segments:
            # return the space as holes
            self.holes.append({'start': seg.base_address, 'size': seg.size})
            # deleting the sgment from the reserved processes table
            self.allocated_segments = [s for s in self.allocated_segments if s != seg]
            
        self._merge_holes()
        return True

    def _merge_holes(self):
        if not self.holes: return
        self.holes.sort(key=lambda x: x['start'])
        merged = []
        current = self.holes[0]
        
        for next_hole in self.holes[1:]:
            if current['start'] + current['size'] == next_hole['start']:
                current['size'] += next_hole['size']
            else:
                merged.append(current)
                current = next_hole
        merged.append(current)
        self.holes = merged