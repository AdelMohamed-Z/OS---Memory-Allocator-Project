from segment import Segment
class process:
    def __init__(self, name, segments_data):
        self.name = name  
        self.segments = []
        # converting input data into segments
        for s_name, s_size in segments_data.items():
            self.segments.append(Segment(s_name, s_size))