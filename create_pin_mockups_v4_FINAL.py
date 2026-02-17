import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
from matplotlib.patches import FancyBboxPatch, Rectangle, FancyArrowPatch
import matplotlib.lines as mlines

def draw_box(ax, x, y, width, height, text, bg_color='white', border_color='black', text_color='black', fontsize=11, bold=False):
    """Draw a rectangular box with text"""
    box = Rectangle((x, y), width, height, facecolor=bg_color, edgecolor=border_color, linewidth=2.5)
    ax.add_patch(box)
    weight = 'bold' if bold else 'normal'
    lines = text.split('\n')
    if len(lines) == 1:
        ax.text(x + width/2, y + height/2, text, ha='center', va='center',
                fontsize=fontsize, weight=weight, color=text_color)
    else:
        total_height = len(lines) * 0.25
        start_y = y + height/2 + total_height/2
        for i, line in enumerate(lines):
            y_pos = start_y - i * 0.25
            ax.text(x + width/2, y_pos, line, ha='center', va='center',
                    fontsize=fontsize-1, weight=weight, color=text_color)

def draw_pin_dots(ax, x, y, filled=[False, False, False, False]):
    """Draw 4 PIN entry dots"""
    for i in range(4):
        circle = plt.Circle((x + i * 0.9, y), 0.3,
                          facecolor='#2196F3' if filled[i] else 'white',
                          edgecolor='black', linewidth=3)
        ax.add_patch(circle)

def draw_numpad(ax, x, y, spacing=1.4):
    """Draw numeric keypad"""
    buttons = [
        ['1', '2', '3'],
        ['4', '5', '6'],
        ['7', '8', '9'],
        ['<-', '0', 'OK']
    ]
    for row_idx, row in enumerate(buttons):
        for col_idx, btn in enumerate(row):
            btn_x = x + col_idx * spacing
            btn_y = y - row_idx * 1
            draw_box(ax, btn_x, btn_y, 1.2, 0.8, btn,
                    bg_color='#E0E0E0', text_color='black', fontsize=12, bold=True)

def draw_arrow(ax, x1, y1, x2, y2, label=''):
    """Draw an arrow with label"""
    arrow = FancyArrowPatch((x1, y1), (x2, y2),
                          arrowstyle='->', mutation_scale=20, linewidth=2.5,
                          color='black')
    ax.add_patch(arrow)
    if label:
        mid_x, mid_y = (x1 + x2) / 2, (y1 + y2) / 2
        ax.text(mid_x, mid_y + 0.2, label, fontsize=9,
                bbox=dict(boxstyle='round,pad=0.3', facecolor='yellow', alpha=0.8, linewidth=1.5, edgecolor='black'))

# ===== PIN SETUP SCREEN V4 FINAL =====
fig, ax = plt.subplots(figsize=(10, 14))
ax.set_xlim(0, 10)
ax.set_ylim(0, 14)
ax.axis('off')

# Title bar
draw_box(ax, 0.5, 12.8, 9, 1, 'PIN Setup Screen',
        bg_color='#2196F3', text_color='white', fontsize=16, bold=True)

# Header text
ax.text(5, 12, 'Set Up Your Security PIN', ha='center', fontsize=15, weight='bold')
ax.text(5, 11.4, 'Create a 4-digit PIN to secure your app', ha='center', fontsize=11, style='italic')

# Step indicators - both steps shown
step1_box = Rectangle((1.5, 10.5), 2.5, 0.7, facecolor='#4CAF50', edgecolor='black', linewidth=2.5)
ax.add_patch(step1_box)
ax.text(2.75, 10.85, 'Step 1: Enter', ha='center', va='center', fontsize=10, weight='bold', color='white')

step2_box = Rectangle((6, 10.5), 2.5, 0.7, facecolor='#9E9E9E', edgecolor='black', linewidth=2.5)
ax.add_patch(step2_box)
ax.text(7.25, 10.85, 'Step 2: Confirm', ha='center', va='center', fontsize=10, weight='bold', color='white')

# Arrow between steps
draw_arrow(ax, 4.2, 10.85, 5.8, 10.85)

# PIN dots with label
ax.text(5, 9.6, 'Enter PIN:', ha='center', fontsize=13, weight='bold')
draw_pin_dots(ax, 2.7, 8.9, filled=[True, True, False, False])

# Arrow annotation
draw_arrow(ax, 6.5, 8.9, 7.5, 8.9)
ax.text(8.2, 8.9, 'Progress\nindicator', fontsize=9, ha='left', va='center',
        bbox=dict(boxstyle='round,pad=0.4', facecolor='#E3F2FD', edgecolor='#2196F3', linewidth=2))

# Numpad
draw_numpad(ax, 2.2, 6.8, spacing=1.5)

# Small note next to keypad
ax.text(6.8, 5.5, 'Use <- to\ndelete digit', fontsize=8, ha='center', va='center',
        bbox=dict(boxstyle='round,pad=0.3', facecolor='#FFF9C4', edgecolor='#FFC107', linewidth=1.5))

# Info box below numpad
info_box = Rectangle((1, 2.8), 8, 2, facecolor='#E3F2FD', edgecolor='#2196F3', linewidth=3)
ax.add_patch(info_box)
ax.text(5, 4.3, 'Instructions:', ha='center', fontsize=12, weight='bold')
ax.text(5, 3.9, '1. Enter a 4-digit PIN using the keypad', ha='center', fontsize=10)
ax.text(5, 3.5, '2. Press OK when all 4 digits are entered', ha='center', fontsize=10)
ax.text(5, 3.1, '3. You will then be asked to re-enter for confirmation', ha='center', fontsize=10)

# Flow annotation
flow_box = Rectangle((1, 1.5), 8, 0.9, facecolor='#FFF9C4', edgecolor='#FFC107', linewidth=2.5)
ax.add_patch(flow_box)
ax.text(5, 1.95, 'After confirmation, PIN is saved and you proceed to Home Screen', ha='center',
        fontsize=10, style='italic', weight='bold')

# Note at bottom
note_box = Rectangle((0.5, 0.3), 9, 1, facecolor='#FFF3E0', edgecolor='#FF9800', linewidth=2.5)
ax.add_patch(note_box)
ax.text(5, 0.9, 'Note: This screen appears only on first app launch.', ha='center', fontsize=9, weight='bold')
ax.text(5, 0.6, 'PIN stored securely using SharedPreferences (Android local storage).', ha='center', fontsize=9, style='italic')

plt.tight_layout()
plt.savefig('pin_setup_FINAL.png', dpi=300, bbox_inches='tight', facecolor='white')
print("PIN Setup Screen FINAL created!")
plt.close()

# ===== PIN LOCK SCREEN V4 FINAL =====
fig, ax = plt.subplots(figsize=(10, 14))
ax.set_xlim(0, 10)
ax.set_ylim(0, 14)
ax.axis('off')

# Title bar
draw_box(ax, 0.5, 12.8, 9, 1, 'PIN Lock Screen',
        bg_color='#2196F3', text_color='white', fontsize=16, bold=True)

# Header text
ax.text(5, 12, 'Enter PIN to Unlock', ha='center', fontsize=15, weight='bold')
ax.text(5, 11.4, 'Enter your 4-digit PIN to access the app', ha='center', fontsize=11, style='italic')

# PIN dots with label
ax.text(5, 10.5, 'PIN:', ha='center', fontsize=13, weight='bold')
draw_pin_dots(ax, 2.8, 9.7, filled=[True, False, False, False])

# Error message area (with annotation showing it's conditional)
error_box = Rectangle((1.5, 8.8), 7, 0.7, facecolor='#FFEBEE', edgecolor='#F44336', linewidth=3)
ax.add_patch(error_box)
ax.text(5, 9.15, 'Incorrect PIN. Try again.', ha='center', fontsize=11, color='#F44336', weight='bold')

# Annotation for error (side note with arrow)
ax.text(0.3, 9.15, 'Conditional:\nonly shown\nif incorrect', fontsize=7, ha='left', va='center',
        bbox=dict(boxstyle='round,pad=0.3', facecolor='#FFEBEE', edgecolor='#F44336', linewidth=2))
draw_arrow(ax, 1.2, 9.15, 1.4, 9.15)

# Numpad
draw_numpad(ax, 2.2, 7.6, spacing=1.5)

# Small note next to keypad
ax.text(6.8, 6.3, 'Use <- to\ndelete digit\n\nPress OK\nto submit', fontsize=8, ha='center', va='center',
        bbox=dict(boxstyle='round,pad=0.3', facecolor='#E3F2FD', edgecolor='#2196F3', linewidth=1.5))

# Flow annotations BELOW numpad - properly positioned
ax.text(5, 3, 'What Happens Next:', ha='center', fontsize=12, weight='bold')

flow_correct = Rectangle((0.8, 1.5), 4, 1.2, facecolor='#E8F5E9', edgecolor='#4CAF50', linewidth=3)
ax.add_patch(flow_correct)
ax.text(2.8, 2.3, 'If PIN is Correct:', ha='center', fontsize=10, weight='bold', color='#4CAF50')
ax.text(2.8, 1.9, 'Navigate to Home Screen\nand grant access', ha='center', fontsize=9)

flow_incorrect = Rectangle((5.2, 1.5), 4, 1.2, facecolor='#FFEBEE', edgecolor='#F44336', linewidth=3)
ax.add_patch(flow_incorrect)
ax.text(7.2, 2.3, 'If PIN is Incorrect:', ha='center', fontsize=10, weight='bold', color='#F44336')
ax.text(7.2, 1.9, 'Show error message\nand clear PIN dots', ha='center', fontsize=9)

# Note at bottom
note_box = Rectangle((0.5, 0.3), 9, 1, facecolor='#FFF3E0', edgecolor='#FF9800', linewidth=2.5)
ax.add_patch(note_box)
ax.text(5, 0.9, 'Note: This screen appears every time the app is opened.', ha='center', fontsize=9, weight='bold')
ax.text(5, 0.6, 'PIN validated against value stored in SharedPreferences.', ha='center', fontsize=9, style='italic')

plt.tight_layout()
plt.savefig('pin_lock_FINAL.png', dpi=300, bbox_inches='tight', facecolor='white')
print("PIN Lock Screen FINAL created!")
plt.close()

print("\n" + "="*60)
print("ALL PIN SCREEN MOCKUPS COMPLETED!")
print("="*60)
print("\nFinal files:")
print("1. pin_setup_FINAL.png")
print("2. pin_lock_FINAL.png")
print("\nThese are IB-ready wireframe mockups with:")
print("- Clear labels and annotations")
print("- Flow indicators")
print("- Conditional states marked")
print("- Professional IB Criterion B style")
