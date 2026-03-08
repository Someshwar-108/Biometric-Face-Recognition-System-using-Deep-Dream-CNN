"""
Configuration for the Face Recognition Web App.
Update these mappings to match your trained model and student roster.

CNN outputs class indices 0, 1, 2, ... (one per person in training data).
Map each index to (roll_number, display_name) for attendance.
"""

# Map CNN class index -> (roll_number, display_name)
# Default: matches demo dataset (Aniket, dhoni, kalam, modi, virat) and sample roster
CLASS_LABELS = {
    0: ('164G1A0571', 'Aniket'),       # or 'Priya Ranjan' for your roster
    1: ('164G1A05B0', 'dhoni'),        # or 'Syam Kakarla'
    2: ('164G1A0584', 'kalam'),        # or 'Sai Charan'
    3: ('164G1A0589', 'modi'),         # or 'Sai Rahul'
    4: ('164G1A0590', 'virat'),        # add 5th if needed
}

# Legacy format for backward compatibility (index -> roll_no only)
def get_class_labels_dict():
    return {i: roll for i, (roll, _) in CLASS_LABELS.items()}

def get_names_dict():
    return {i: name for i, (_, name) in CLASS_LABELS.items()}
