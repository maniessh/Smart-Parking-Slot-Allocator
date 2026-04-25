def allocate_slot(cursor, user_type):
    # Emergency → nearest any slot
    if user_type == 'emergency':
        cursor.execute("SELECT * FROM slots WHERE status='free' ORDER BY distance LIMIT 1")
    
    # Staff → reserved first
    elif user_type == 'staff':
        cursor.execute("SELECT * FROM slots WHERE status='free' AND type='reserved' ORDER BY distance LIMIT 1")
        slot = cursor.fetchone()
        if not slot:
            cursor.execute("SELECT * FROM slots WHERE status='free' ORDER BY distance LIMIT 1")
    
    # Student → normal slots
    else:
        cursor.execute("SELECT * FROM slots WHERE status='free' AND type='normal' ORDER BY distance LIMIT 1")

    return cursor.fetchone()