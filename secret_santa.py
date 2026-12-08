# List of total santas
santa_list = [
    'Person0'   ,
    'Person1'   ,
    'Person2'   ,
    'Person3'   ,
    'Person4'   ,
    'Person5'   ,
    'Person6'   ,
    'Person7'   ,
    'Person8'   ,
    'Person9'
]

known_secret_santa = {}
for item in santa_list:
    known_secret_santa[item] = 'UNK'

# Special Exclusions that some people can't have i.e. their own partners
exclusions = {
    'Person0'   : ['Person6'    ],
    'Person1'   : ['Person7'    ],
    'Person2'   : ['Person8'    ],
    'Person3'   : ['Person9'    ],
    'Person4'   : ['Person5'    ],
    'Person5'   : ['Person4'    ],
    'Person6'   : ['Person0'    ],
    'Person7'   : ['Person1'    ],
    'Person8'   : ['Person2'    ],
    'Person9'   : ['Person3'    ]
}


#################################################
# Tests to see if item can be added to the list #
#################################################

def item_is_compatible(state, item, insert_item):

    # If someone has this person, return False
    for santa in santa_list:
        if state[santa] == insert_item:
            return False
    
    # If this person has no person,
    #    is not picking who has them,
    #    is not picking a special case exclusion
    #    and is not picking themselves,
    # then it is valid
    return 'UNK' in state[item]                 and \
            state[insert_item] != item          and \
            insert_item not in exclusions[item] and \
            item != insert_item

################################
# Prints the secret santa list #
################################

def print_state(state):
    print('---------')
    for item in santa_list:
        print(f'{item} : {state[item]}')
    print('---------\n\n')


#####################################
# Solve via recursive Back Tracking #
#####################################

def back_tracking(state, empties):

    # If there is no longer any items in the 'santa list' to choose from, it is solved!
    # Note: using this instead of checking the whole list to see if any UNK strings are left to save time
    if empties == 0:
        return True

    # Loop through each item in the list
    for item in santa_list:
        
        # If that item has already chosen someone, ignore this item and move on (Time saver line)
        if state[item] != 'UNK':
            continue
        
        # Loop through each choice for each item (which is the same as the list of items)
        for insert_item in santa_list:
            
            # If that item is insertable into this spot,
            if item_is_compatible(state, item, insert_item):
                
                # Then insert the item into that spot
                state[item] = insert_item

                # recall back_tracking and see if this item is compatible when all items are inserted
                if back_tracking(state, empties - 1):
                    return True

                # If that back_tracking choice does not work further down the line,
                # Undo the choice
                state[item] = 'UNK'
    return False


# PUT WHO YOU KNOW HERE
known_secret_santa['Person0']   = 'Person3'
known_secret_santa['Person6']   = 'Person7'

known_items = []
for item in santa_list:
    if not 'UNK' in known_secret_santa[item]:
        known_items.append(item)

back_tracking(known_secret_santa, len(santa_list) - len(known_items))
print_state(known_secret_santa)