import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
from matplotlib.patches import FancyBboxPatch, Rectangle
import matplotlib.lines as mlines

def draw_box(ax, x, y, width, height, text, bg_color='white', border_color='black', text_color='black', fontsize=11, bold=False):
    """Draw a rectangular box with text"""
    box = Rectangle((x, y), width, height, facecolor=bg_color, edgecolor=border_color, linewidth=2)
    ax.add_patch(box)
    weight = 'bold' if bold else 'normal'
    ax.text(x + width/2, y + height/2, text, ha='center', va='center',
            fontsize=fontsize, weight=weight, color=text_color)

def draw_pin_dots(ax, x, y, filled=[False, False, False, False]):
    """Draw 4 PIN entry dots"""
    for i in range(4):
        circle = plt.Circle((x + i * 0.7, y), 0.25,
                          facecolor='#2196F3' if filled[i] else 'white',
                          edgecolor='black', linewidth=2)
        ax.add_patch(circle)

def draw_numpad(ax, x, y):
    """Draw numeric keypad"""
    buttons = [
        ['1', '2', '3'],
        ['4', '5', '6'],
        ['7', '8', '9'],
        ['←', '0', '✓']
    ]
    for row_idx, row in enumerate(buttons):
        for col_idx, btn in enumerate(row):
            btn_x = x + col_idx * 1.1
            btn_y = y - row_idx * 0.8
            draw_box(ax, btn_x, btn_y, 0.9, 0.6, btn,
                    bg_color='#E0E0E0', text_color='black', fontsize=12, bold=True)

# ===== PIN SETUP SCREEN V1 =====
fig, ax = plt.subplots(figsize=(8, 12))
ax.set_xlim(0, 8)
ax.set_ylim(0, 12)
ax.axis('off')

# Title bar
draw_box(ax, 0.5, 10.8, 7, 0.8, 'PIN Setup Screen',
        bg_color='#2196F3', text_color='white', fontsize=14, bold=True)

# Header text
ax.text(4, 10, '🔒 Set Up Your Security PIN', ha='center', fontsize=13, weight='bold')
ax.text(4, 9.4, 'Create a 4-digit PIN to secure your app', ha='center', fontsize=10, style='italic')

# PIN dots
ax.text(4, 8.5, 'Enter PIN:', ha='center', fontsize=11, weight='bold')
draw_pin_dots(ax, 2.5, 8, filled=[True, True, False, False])

# Numpad
draw_numpad(ax, 2.5, 6.8)

# Info box
info_box = Rectangle((1, 2.5), 6, 1.5, facecolor='#E3F2FD', edgecolor='#2196F3', linewidth=2)
ax.add_patch(info_box)
ax.text(4, 3.5, 'Instructions:', ha='center', fontsize=10, weight='bold')
ax.text(4, 3.1, '1. Enter a 4-digit PIN', ha='center', fontsize=9)
ax.text(4, 2.8, '2. Confirm by re-entering the PIN', ha='center', fontsize=9)

# Note at bottom
note_box = Rectangle((0.5, 0.5), 7, 1.2, facecolor='#FFF3E0', edgecolor='#FF9800', linewidth=2)
ax.add_patch(note_box)
ax.text(4, 1.1, 'Note: This screen appears only on first app launch.\nPIN is stored securely in SharedPreferences.',
        ha='center', fontsize=9, style='italic')

plt.tight_layout()
plt.savefig('pin_setup_v1.png', dpi=300, bbox_inches='tight', facecolor='white')
print("PIN Setup Screen V1 created!")
plt.close()

# ===== PIN LOCK SCREEN V1 =====
fig, ax = plt.subplots(figsize=(8, 12))
ax.set_xlim(0, 8)
ax.set_ylim(0, 12)
ax.axis('off')

# Title bar
draw_box(ax, 0.5, 10.8, 7, 0.8, 'PIN Lock Screen',
        bg_color='#2196F3', text_color='white', fontsize=14, bold=True)

# Header text
ax.text(4, 10, '🔒 Enter PIN to Unlock', ha='center', fontsize=13, weight='bold')
ax.text(4, 9.4, 'Enter your 4-digit PIN', ha='center', fontsize=10, style='italic')

# PIN dots
ax.text(4, 8.5, 'PIN:', ha='center', fontsize=11, weight='bold')
draw_pin_dots(ax, 2.5, 8, filled=[True, False, False, False])

# Error message area
error_box = Rectangle((1.5, 7.2), 5, 0.5, facecolor='#FFEBEE', edgecolor='#F44336', linewidth=2)
ax.add_patch(error_box)
ax.text(4, 7.45, 'Incorrect PIN. Try again.', ha='center', fontsize=10, color='#F44336', weight='bold')

# Numpad
draw_numpad(ax, 2.5, 6)

# Info box
info_box = Rectangle((1, 2.5), 6, 1, facecolor='#E3F2FD', edgecolor='#2196F3', linewidth=2)
ax.add_patch(info_box)
ax.text(4, 3, 'Use ← to delete last digit', ha='center', fontsize=9)
ax.text(4, 2.7, 'Press ✓ to submit PIN', ha='center', fontsize=9)

# Note at bottom
note_box = Rectangle((0.5, 0.5), 7, 1.2, facecolor='#FFF3E0', edgecolor='#FF9800', linewidth=2)
ax.add_patch(note_box)
ax.text(4, 1.1, 'Note: This screen appears every time you open the app.\nPIN is validated against stored SharedPreferences.',
        ha='center', fontsize=9, style='italic')

plt.tight_layout()
plt.savefig('pin_lock_v1.png', dpi=300, bbox_inches='tight', facecolor='white')
print("PIN Lock Screen V1 created!")
plt.close()

print("\nReview both screens for issues...")
