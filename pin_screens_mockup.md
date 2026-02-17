# NEW SCREENS TO ADD - PIN SECURITY

## 0. PIN Setup Screen (First Launch)

```
┌─────────────────────────────┐
│      🔒 Set Up PIN         │
├─────────────────────────────┤
│                             │
│          🔒 (icon)          │
│                             │
│     Create a 4-digit PIN    │
│                             │
│                             │
│     ○  ○  ○  ○             │  ← PIN dots (fill as user types)
│                             │
│                             │
│     ┌───┐ ┌───┐ ┌───┐      │
│     │ 1 │ │ 2 │ │ 3 │      │
│     └───┘ └───┘ └───┘      │
│                             │
│     ┌───┐ ┌───┐ ┌───┐      │
│     │ 4 │ │ 5 │ │ 6 │      │
│     └───┘ └───┘ └───┘      │
│                             │
│     ┌───┐ ┌───┐ ┌───┐      │
│     │ 7 │ │ 8 │ │ 9 │      │
│     └───┘ └───┘ └───┘      │
│                             │
│           ┌───┐ ┌───┐      │
│           │ 0 │ │ ⌫ │      │  ← Backspace button
│           └───┘ └───┘      │
│                             │
└─────────────────────────────┘
```

**Description Box:**
```
First-time setup for app security.
User creates 4-digit PIN:
1. User taps numbers on keypad
2. Blue dots fill as digits entered
3. After 4 digits → Screen asks to confirm
4. User re-enters PIN
5. If match → Save PIN, go to Home
6. If no match → Error, reset
PIN stored locally using
shared_preferences package
```

---

## 0. PIN Lock Screen (Every Reopen)

```
┌─────────────────────────────┐
│        Enter PIN            │
├─────────────────────────────┤
│                             │
│          🔓 (icon)          │
│                             │
│   Unlock Pharmacy Inventory │
│                             │
│                             │
│     ●  ●  ○  ○             │  ← Dots (filled = entered, empty = waiting)
│                             │
│  [Incorrect PIN. Try again.]│  ← Error message (if wrong)
│                             │
│     ┌───┐ ┌───┐ ┌───┐      │
│     │ 1 │ │ 2 │ │ 3 │      │
│     └───┘ └───┘ └───┘      │
│                             │
│     ┌───┐ ┌───┐ ┌───┐      │
│     │ 4 │ │ 5 │ │ 6 │      │
│     └───┘ └───┘ └───┘      │
│                             │
│     ┌───┐ ┌───┐ ┌───┐      │
│     │ 7 │ │ 8 │ │ 9 │      │
│     └───┘ └───┘ └───┘      │
│                             │
│           ┌───┐ ┌───┐      │
│           │ 0 │ │ ⌫ │      │
│           └───┘ └───┘      │
│                             │
└─────────────────────────────┘
```

**Description Box:**
```
Authentication screen shown every
time app is reopened or closed.
Validates user-entered PIN against
stored PIN:
- Correct PIN → Home Screen
- Wrong PIN → Error message shown
- Can retry unlimited times
- Backspace button to fix mistakes
Prevents unauthorized access to
sensitive pharmacy data.
```
