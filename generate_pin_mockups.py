import matplotlib.pyplot as plt
import matplotlib.patches as patches
from matplotlib.patches import FancyBboxPatch, Circle
import matplotlib.lines as mlines

def create_pin_setup_screen():
    fig, ax = plt.subplots(figsize=(10, 8))
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 8)
    ax.axis('off')

    # Phone frame
    phone_frame = FancyBboxPatch((1, 0.5), 4, 7,
                                  boxstyle="round,pad=0.05",
                                  edgecolor='black', facecolor='white', linewidth=2)
    ax.add_patch(phone_frame)

    # Header bar (blue)
    header = FancyBboxPatch((1, 7), 4, 0.5,
                             boxstyle="round,pad=0.02",
                             edgecolor='black', facecolor='#64B5F6', linewidth=2)
    ax.add_patch(header)
    ax.text(3, 7.25, 'Set Up PIN', fontsize=14, fontweight='bold',
            ha='center', va='center', color='white')

    # Lock icon
    lock_circle = Circle((3, 6.2), 0.25, color='#2196F3', alpha=0.3)
    ax.add_patch(lock_circle)
    # Lock icon as text
    ax.text(3, 6.2, 'LOCK', fontsize=12, ha='center', va='center',
           bbox=dict(boxstyle='round', facecolor='#2196F3', alpha=0.5, edgecolor='none'),
           color='white', fontweight='bold')

    # Subtitle
    ax.text(3, 5.6, 'Create a 4-digit PIN', fontsize=10, ha='center', color='gray')

    # PIN dots
    dot_y = 5.0
    dot_colors = ['#2196F3', '#2196F3', '#E0E0E0', '#E0E0E0']  # First 2 filled
    for i, color in enumerate(dot_colors):
        dot_x = 2.0 + i * 0.5
        dot = Circle((dot_x, dot_y), 0.1, color=color, ec='black', linewidth=1)
        ax.add_patch(dot)

    # Number pad (3x3 grid + 0)
    button_size = 0.5
    button_spacing = 0.7
    start_x = 1.7
    start_y = 3.8

    numbers = [
        ['1', '2', '3'],
        ['4', '5', '6'],
        ['7', '8', '9']
    ]

    for row_idx, row in enumerate(numbers):
        for col_idx, num in enumerate(row):
            x = start_x + col_idx * button_spacing
            y = start_y - row_idx * button_spacing

            # Button circle
            button = Circle((x, y), button_size/2, color='white',
                           ec='#2196F3', linewidth=2)
            ax.add_patch(button)

            # Number text
            ax.text(x, y, num, fontsize=16, fontweight='bold',
                   ha='center', va='center', color='#2196F3')

    # Zero button
    zero_x = start_x + button_spacing
    zero_y = start_y - 3 * button_spacing
    zero_button = Circle((zero_x, zero_y), button_size/2, color='white',
                         ec='#2196F3', linewidth=2)
    ax.add_patch(zero_button)
    ax.text(zero_x, zero_y, '0', fontsize=16, fontweight='bold',
           ha='center', va='center', color='#2196F3')

    # Backspace button
    back_x = start_x + 2 * button_spacing
    back_y = start_y - 3 * button_spacing
    back_button = Circle((back_x, back_y), button_size/2, color='#FFCDD2',
                         ec='#E57373', linewidth=2)
    ax.add_patch(back_button)
    ax.text(back_x, back_y, '⌫', fontsize=16, fontweight='bold',
           ha='center', va='center', color='#D32F2F')

    # Description box
    desc_box = FancyBboxPatch((5.5, 4.5), 4, 2.5,
                              boxstyle="round,pad=0.1",
                              edgecolor='#2196F3', facecolor='#E3F2FD', linewidth=2)
    ax.add_patch(desc_box)

    desc_text = [
        'First-time setup for app',
        'security. User creates 4-digit',
        'PIN and confirms it:',
        '• Enter 4 digits',
        '• Re-enter to confirm',
        '• If match → Home Screen',
        '• If no match → Error, retry',
        '',
        'PIN stored securely using',
        'shared_preferences package'
    ]

    y_pos = 6.7
    for line in desc_text:
        ax.text(5.7, y_pos, line, fontsize=8, va='top', family='sans-serif')
        y_pos -= 0.2

    plt.tight_layout()
    plt.savefig('pin_setup_screen.png', dpi=300, bbox_inches='tight', facecolor='white')
    print("Created: pin_setup_screen.png")
    plt.close()


def create_pin_lock_screen():
    fig, ax = plt.subplots(figsize=(10, 8))
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 8)
    ax.axis('off')

    # Phone frame
    phone_frame = FancyBboxPatch((1, 0.5), 4, 7,
                                  boxstyle="round,pad=0.05",
                                  edgecolor='black', facecolor='white', linewidth=2)
    ax.add_patch(phone_frame)

    # Header bar (blue)
    header = FancyBboxPatch((1, 7), 4, 0.5,
                             boxstyle="round,pad=0.02",
                             edgecolor='black', facecolor='#64B5F6', linewidth=2)
    ax.add_patch(header)
    ax.text(3, 7.25, 'Enter PIN', fontsize=14, fontweight='bold',
            ha='center', va='center', color='white')

    # Lock icon (open)
    lock_circle = Circle((3, 6.2), 0.25, color='#4CAF50', alpha=0.3)
    ax.add_patch(lock_circle)
    # Lock icon as text
    ax.text(3, 6.2, 'LOCK', fontsize=12, ha='center', va='center',
           bbox=dict(boxstyle='round', facecolor='#4CAF50', alpha=0.5, edgecolor='none'),
           color='white', fontweight='bold')

    # Subtitle
    ax.text(3, 5.6, 'Unlock Pharmacy Inventory', fontsize=10, ha='center', color='gray')

    # PIN dots (2 filled, 2 empty - showing user entering)
    dot_y = 5.0
    dot_colors = ['#2196F3', '#2196F3', '#E0E0E0', '#E0E0E0']
    for i, color in enumerate(dot_colors):
        dot_x = 2.0 + i * 0.5
        dot = Circle((dot_x, dot_y), 0.1, color=color, ec='black', linewidth=1)
        ax.add_patch(dot)

    # Error message (shown when wrong PIN)
    error_box = FancyBboxPatch((1.5, 4.5), 3, 0.3,
                                boxstyle="round,pad=0.05",
                                edgecolor='none', facecolor='#FFEBEE', linewidth=0)
    ax.add_patch(error_box)
    ax.text(3, 4.65, 'Incorrect PIN. Try again.', fontsize=8,
           ha='center', va='center', color='#D32F2F', style='italic')

    # Number pad (3x3 grid + 0)
    button_size = 0.5
    button_spacing = 0.7
    start_x = 1.7
    start_y = 3.6

    numbers = [
        ['1', '2', '3'],
        ['4', '5', '6'],
        ['7', '8', '9']
    ]

    for row_idx, row in enumerate(numbers):
        for col_idx, num in enumerate(row):
            x = start_x + col_idx * button_spacing
            y = start_y - row_idx * button_spacing

            # Button circle
            button = Circle((x, y), button_size/2, color='white',
                           ec='#2196F3', linewidth=2)
            ax.add_patch(button)

            # Number text
            ax.text(x, y, num, fontsize=16, fontweight='bold',
                   ha='center', va='center', color='#2196F3')

    # Zero button
    zero_x = start_x + button_spacing
    zero_y = start_y - 3 * button_spacing
    zero_button = Circle((zero_x, zero_y), button_size/2, color='white',
                         ec='#2196F3', linewidth=2)
    ax.add_patch(zero_button)
    ax.text(zero_x, zero_y, '0', fontsize=16, fontweight='bold',
           ha='center', va='center', color='#2196F3')

    # Backspace button
    back_x = start_x + 2 * button_spacing
    back_y = start_y - 3 * button_spacing
    back_button = Circle((back_x, back_y), button_size/2, color='#FFCDD2',
                         ec='#E57373', linewidth=2)
    ax.add_patch(back_button)
    ax.text(back_x, back_y, '⌫', fontsize=16, fontweight='bold',
           ha='center', va='center', color='#D32F2F')

    # Description box
    desc_box = FancyBboxPatch((5.5, 4.2), 4, 2.8,
                              boxstyle="round,pad=0.1",
                              edgecolor='#2196F3', facecolor='#E3F2FD', linewidth=2)
    ax.add_patch(desc_box)

    desc_text = [
        'Authentication screen shown',
        'every time app is reopened.',
        '',
        'Validates user-entered PIN',
        'against stored PIN:',
        '• Correct PIN → Home Screen',
        '• Wrong PIN → Error message',
        '• Can retry unlimited times',
        '• Backspace to fix mistakes',
        '',
        'Prevents unauthorized access',
        'to sensitive pharmacy data.'
    ]

    y_pos = 6.8
    for line in desc_text:
        ax.text(5.7, y_pos, line, fontsize=8, va='top', family='sans-serif')
        y_pos -= 0.2

    plt.tight_layout()
    plt.savefig('pin_lock_screen.png', dpi=300, bbox_inches='tight', facecolor='white')
    print("Created: pin_lock_screen.png")
    plt.close()


def create_updated_home_screen():
    fig, ax = plt.subplots(figsize=(10, 8))
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 8)
    ax.axis('off')

    # Phone frame
    phone_frame = FancyBboxPatch((1, 0.5), 4, 7,
                                  boxstyle="round,pad=0.05",
                                  edgecolor='black', facecolor='white', linewidth=2)
    ax.add_patch(phone_frame)

    # Header bar (blue)
    header = FancyBboxPatch((1, 7), 4, 0.5,
                             boxstyle="round,pad=0.02",
                             edgecolor='black', facecolor='#2196F3', linewidth=2)
    ax.add_patch(header)
    ax.text(3, 7.25, 'Pharmacy Inventory', fontsize=14, fontweight='bold',
            ha='center', va='center', color='white')

    # 2x2 Grid of cards
    cards = [
        {'x': 1.5, 'y': 5.5, 'color': '#4CAF50', 'icon': '📦', 'label': 'View\nProducts'},
        {'x': 3.5, 'y': 5.5, 'color': '#FF9800', 'icon': '➕', 'label': 'Add\nProduct'},
        {'x': 1.5, 'y': 3.5, 'color': '#9C27B0', 'icon': '🛒', 'label': 'New\nTransaction'},
        {'x': 3.5, 'y': 3.5, 'color': '#F44336', 'icon': '📜', 'label': 'Transaction\nHistory'},
    ]

    for card in cards:
        # Card background
        card_box = FancyBboxPatch((card['x'], card['y']), 1.3, 1.3,
                                  boxstyle="round,pad=0.05",
                                  edgecolor='black', facecolor='white', linewidth=2)
        ax.add_patch(card_box)

        # Icon circle
        icon_circle = Circle((card['x'] + 0.65, card['y'] + 0.9), 0.25,
                            color=card['color'], alpha=0.3)
        ax.add_patch(icon_circle)
        ax.text(card['x'] + 0.65, card['y'] + 0.9, card['icon'], fontsize=20,
               ha='center', va='center')

        # Label
        ax.text(card['x'] + 0.65, card['y'] + 0.4, card['label'], fontsize=9,
               ha='center', va='center', fontweight='bold')

    # Description box
    desc_box = FancyBboxPatch((5.5, 5), 4, 2,
                              boxstyle="round,pad=0.1",
                              edgecolor='#2196F3', facecolor='#E3F2FD', linewidth=2)
    ax.add_patch(desc_box)

    desc_text = [
        'Main dashboard with 4',
        'navigation cards in 2x2 grid.',
        '',
        'User taps card to navigate',
        'to respective function:',
        '• Green: View all products',
        '• Orange: Add new product',
        '• Purple: Process sale',
        '• Red: View transaction history',
    ]

    y_pos = 6.8
    for line in desc_text:
        ax.text(5.7, y_pos, line, fontsize=8, va='top', family='sans-serif')
        y_pos -= 0.2

    plt.tight_layout()
    plt.savefig('home_screen_updated.png', dpi=300, bbox_inches='tight', facecolor='white')
    print("Created: home_screen_updated.png")
    plt.close()


if __name__ == '__main__':
    print("Generating PIN screen mockups...")
    create_pin_setup_screen()
    create_pin_lock_screen()
    create_updated_home_screen()
    print("\nAll mockups generated successfully!")
    print("Files created:")
    print("  - pin_setup_screen.png")
    print("  - pin_lock_screen.png")
    print("  - home_screen_updated.png")
