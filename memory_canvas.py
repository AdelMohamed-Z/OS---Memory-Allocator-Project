import matplotlib.pyplot as plt
import matplotlib.patches as patches

class MemoryCanvas:
    def __init__(self, memory_manager):
        self.memory_manager = memory_manager
        self.total_size = memory_manager.total_size

    def draw_layout(self):
        
        # configuring the figure 
        fig, ax = plt.subplots(figsize=(6, 8))
        ax.set_xlim(0, 10) 
        ax.set_ylim(self.total_size, 0) 
        
        # إخفاء المحاور السينينة لأننا لا نحتاجها
        ax.xaxis.set_visible(False)
        ax.set_ylabel("Memory Address")
        ax.set_title("Memory Layout (Segmentation)")

        # 1. Drawing the outer layer for the whole memory
        outer_rect = patches.Rectangle((2, 0), 6, self.total_size, linewidth=2, edgecolor='black', facecolor='lightgrey')
        ax.add_patch(outer_rect)

        # 2. Drawing the empty holes with white
        for hole in self.memory_manager.holes:
            rect = patches.Rectangle((2, hole['start']), 6, hole['size'], 
                                     linewidth=1, edgecolor='black', facecolor='white', hatch='//')
            ax.add_patch(rect)
            ax.text(5, hole['start'] + hole['size']/2, f"Hole\n(Size: {hole['size']})", 
                    ha='center', va='center', fontsize=10, color='gray')
            ax.text(1.8, hole['start'], str(hole['start']), ha='right', va='center', fontsize=9)

        # 3. Drawing the Allocated segments with different colors for each process
        colors = ['#ff9999','#66b3ff','#99ff99','#ffcc99', '#c2c2f0']
        color_index = 0
        
        for p_name, process in self.memory_manager.processes.items():
            current_color = colors[color_index % len(colors)]
            color_index += 1
            
            for seg in process.segments:
                rect = patches.Rectangle((2, seg.base_address), 6, seg.size, 
                                         linewidth=1, edgecolor='black', facecolor=current_color)
                ax.add_patch(rect)
                
                label = f"{p_name}\n({seg.name})"
                ax.text(5, seg.base_address + seg.size/2, label, 
                        ha='center', va='center', fontsize=10, fontweight='bold')
                
                # Adding Addresses for start and end
                ax.text(1.8, seg.base_address, str(seg.base_address), ha='right', va='center', fontsize=9)
                ax.text(1.8, seg.base_address + seg.size, str(seg.base_address + seg.size), ha='right', va='center', fontsize=9)

        # Adding the total size
        ax.text(1.8, self.total_size, str(self.total_size), ha='right', va='center', fontsize=9, fontweight='bold')

        plt.tight_layout()
        plt.show()