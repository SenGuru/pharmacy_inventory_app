import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
from matplotlib.patches import FancyBboxPatch, Rectangle, FancyArrowPatch
import matplotlib.lines as mlines

def draw_box(ax, x, y, width, height, text, bg_color='white', border_color='black', text_color='black', fontsize=11, bold=False):
    """Draw a rectangular box with text"""
    box = Rectangle((x, y), width, height, facecolor=bg_color, edgecolor=border_color, linewidth=2)
    ax.add_patch(box)
    weight = 'bold' if bold else 'normal'
    lines = text.split('\n')
    if len(lines) == 1:
        ax.text(x + width/2, y + height/2, text, ha='center', va='center',
                fontsize=fontsize, weight=weight, color=text_color)
    else:
        line_height = height / (len(lines) + 1)
        for i, line in enumerate(lines):
            y_pos = y + height - (i + 1) * line_height
            ax.text(x + width/2, y_pos, line, ha='center', va='center',
                    fontsize=fontsize, weight=weight, color=text_color)

def draw_pin_dots(ax, x, y, filled=[False, False, False, False]):
    """Draw 4 PIN entry dots"""
    for i in range(4):
        circle = plt.Circle((x + i * 0.8, y), 0.28,
                          facecolor='#2196F3' if filled[i] else 'white',
                          edgecolor='black', linewidth=2.5)
        ax.add_patch(circle)

def draw_numpad(ax, x, y, spacing=1.2):
    """Draw numeric keypad with better spacing"""
    buttons = [
        ['1', '2', '3'],
        ['4', '5', '6'],
        ['7', '8', '9'],
        ['<-', '0', 'OK']
    ]
    for row_idx, row in enumerate(buttons):
        for col_idx, btn in enumerate(row):
            btn_x = x + col_idx * spacing
            btn_y = y - row_idx * 0.9
            draw_box(ax, btn_x, btn_y, 1, 0.7, btn,
                    bg_color='#E0E0E0', text_color='black', fontsize=11, bold=True)

def draw_arrow(ax, x1, y1, x2, y2, label=''):
    """Draw an arrow with label"""
    arrow = FancyArrowPatch((x1, y1), (x2, y2),
                          arrowstyle='->', mutation_scale=20, linewidth=2,
                          color='black')
    ax.add_patch(arrow)
    if label:
        mid_x, mid_y = (x1 + x2) / 2, (y1 + y2) / 2
        ax.text(mid_x, mid_y + 0.2, label, fontsize=9,
                bbox=dict(boxstyle='round,pad=0.3', facecolor='yellow', alpha=0.8))

# ===== PIN SETUP SCREEN V2 =====
fig, ax = plt.subplots(figsize=(9, 13))
ax.set_xlim(0, 9)
ax.set_ylim(0, 13)
ax.axis('off')

# Title bar
draw_box(ax, 0.5, 11.8, 8, 0.9, 'PIN Setup Screen',
        bg_color='#2196F3', text_color='white', fontsize=15, bold=True)

# Header text
ax.text(4.5, 11, 'Set Up Your Security PIN', ha='center', fontsize=14, weight='bold')
ax.text(4.5, 10.4, 'Create a 4-digit PIN to secure your app', ha='center', fontsize=10, style='italic')

# Step indicator
step_box = Rectangle((1, 9.5), 2, 0.6, facecolor='#4CAF50', edgecolor='black', linewidth=2)
ax.add_patch(step_box)
ax.text(2, 9.8, 'Step 1 of 2', ha='center', va='center', fontsize=10, weight='bold', color='white')

# PIN dots with label
ax.text(4.5, 8.8, 'Enter PIN:', ha='center', fontsize=12, weight='bold')
draw_pin_dots(ax, 2.5, 8.2, filled=[True, True, False, False])

# Arrow annotation
draw_arrow(ax, 6.2, 8.2, 7, 8.2)
ax.text(7.5, 8.2, 'Shows entry\nprogress', fontsize=8, ha='left', va='center',
        bbox=dict(boxstyle='round,pad=0.3', facecolor='#E3F2FD', edgecolor='#2196F3'))

# Numpad with better spacing
draw_numpad(ax, 2.3, 6.8, spacing=1.3)

# Info box - more prominent
info_box = Rectangle((1, 3.8), 7, 1.8, facecolor='#E3F2FD', edgecolor='#2196F3', linewidth=2.5)
ax.add_patch(info_box)
ax.text(4.5, 5.2, 'How it works:', ha='center', fontsize=11, weight='bold')
ax.text(4.5, 4.8, '1. Enter a 4-digit PIN', ha='center', fontsize=9)
ax.text(4.5, 4.5, '2. You will be asked to confirm it', ha='center', fontsize=9)
ax.text(4.5, 4.2, '3. Use <- to delete, OK to submit', ha='center', fontsize=9)

# Flow annotation
flow_box = Rectangle((1, 2.5), 7, 0.9, facecolor='#FFF9C4', edgecolor='#FFC107', linewidth=2)
ax.add_patch(flow_box)
ax.text(4.5, 2.95, 'After entering PIN, you will be asked to re-enter', ha='center',
        fontsize=9, style='italic', weight='bold')

# Note at bottom
note_box = Rectangle((0.5, 0.5), 8, 1.5, facecolor='#FFF3E0', edgecolor='#FF9800', linewidth=2)
ax.add_patch(note_box)
ax.text(4.5, 1.5, 'Note:', ha='center', fontsize=10, weight='bold')
ax.text(4.5, 1.1, 'This screen appears only on first app launch.', ha='center', fontsize=9)
ax.text(4.5, 0.8, 'PIN is stored securely using SharedPreferences.', ha='center', fontsize=9, style='italic')

plt.tight_layout()
plt.savefig('pin_setup_v2.png', dpi=300, bbox_inches='tight', facecolor='white')
print("PIN Setup Screen V2 created!")
plt.close()

# ===== PIN LOCK SCREEN V2 =====
fig, ax = plt.subplots(figsize=(9, 13))
ax.set_xlim(0, 9)
ax.set_ylim(0, 13)
ax.axis('off')

# Title bar
draw_box(ax, 0.5, 11.8, 8, 0.9, 'PIN Lock Screen',
        bg_color='#2196F3', text_color='white', fontsize=15, bold=True)

# Header text
ax.text(4.5, 11, 'Enter PIN to Unlock', ha='center', fontsize=14, weight='bold')
ax.text(4.5, 10.4, 'Enter your 4-digit PIN', ha='center', fontsize=10, style='italic')

# PIN dots with label
ax.text(4.5, 9.5, 'PIN:', ha='center', fontsize=12, weight='bold')
draw_pin_dots(ax, 2.6, 8.8, filled=[True, False, False, False])

# Error message area (with annotation showing it's conditional)
error_box = Rectangle((1.5, 7.9), 6, 0.7, facecolor='#FFEBEE', edgecolor='#F44336', linewidth=2.5)
ax.add_patch(error_box)
ax.text(4.5, 8.25, 'Incorrect PIN. Try again.', ha='center', fontsize=10, color='#F44336', weight='bold')

# Annotation for error
ax.text(7.7, 8.25, 'Shown if PIN\nis incorrect', fontsize=8, ha='left', va='center',
        bbox=dict(boxstyle='round,pad=0.3', facecolor='#FFEBEE', edgecolor='#F44336'))

# Numpad with better spacing
draw_numpad(ax, 2.3, 6.5, spacing=1.3)

# Flow annotations
flow_correct = Rectangle((1, 4), 3.2, 1.2, facecolor='#E8F5E9', edgecolor='#4CAF50', linewidth=2)
ax.add_patch(flow_correct)
ax.text(2.6, 4.8, 'If PIN Correct:', ha='center', fontsize=9, weight='bold', color='#4CAF50')
ax.text(2.6, 4.4, 'Navigate to\nHome Screen', ha='center', fontsize=8)

flow_incorrect = Rectangle((5.2, 4), 3.2, 1.2, facecolor='#FFEBEE', edgecolor='#F44336', linewidth=2)
ax.add_patch(flow_incorrect)
ax.text(6.8, 4.8, 'If PIN Incorrect:', ha='center', fontsize=9, weight='bold', color='#F44336')
ax.text(6.8, 4.4, 'Show error &\nclear dots', ha='center', fontsize=8)

# Instructions box
info_box = Rectangle((1, 2.5), 7, 1, facecolor='#E3F2FD', edgecolor='#2196F3', linewidth=2.5)
ax.add_patch(info_box)
ax.text(4.5, 3.2, 'Use <- to delete last digit', ha='center', fontsize=9)
ax.text(4.5, 2.8, 'Press OK to submit PIN', ha='center', fontsize=9)

# Note at bottom
note_box = Rectangle((0.5, 0.5), 8, 1.5, facecolor='#FFF3E0', edgecolor='#FF9800', linewidth=2)
ax.add_patch(note_box)
ax.text(4.5, 1.5, 'Note:', ha='center', fontsize=10, weight='bold')
ax.text(4.5, 1.1, 'This screen appears every time you open the app.', ha='center', fontsize=9)
ax.text(4.5, 0.8, 'PIN is validated against stored SharedPreferences.', ha='center', fontsize=9, style='italic')

plt.tight_layout()
plt.savefig('pin_lock_v2.png', dpi=300, bbox_inches='tight', facecolor='white')
print("PIN Lock Screen V2 created!")
plt.close()

print("\nReview V2 for improvements...")
