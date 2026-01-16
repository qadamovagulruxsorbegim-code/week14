def create_guest_lookup(guest_list):
    lookup = {}
    for guests in guest_list:
        email = guests['email']
        name = guests['name']
        lookup[email] = name
    return lookup


def  categorize_guests(guest_lookup, check_in_emails):
    guest_emails = set(guest_lookup.keys())
    check_ins = set(check_in_emails)

    no_shows = guest_emails - check_ins
    crashers = check_ins - guest_emails
     
    return no_shows , crashers



def generate_badges(guest_lookup, check_in_emails):
     badges = [ 
         f"Welcome, {guest_lookup[email].upper()}!"
         for email in check_in_emails
         if email in guest_lookup
     ]

     return sorted(badges) 
     


guests = [
    {'name': "Alice Smith", 'email': "alice@example.com"},
    {'name': "Bob Jones", 'email': "bob@example.com"},
    {'name': "Charlie Brown", 'email': "char@example.com"}
]

check_ins = ["bob@example.com", "char@example.com", "dave@example.com"]


lookup = create_guest_lookup(guests)

no_shows, crashers = categorize_guests(lookup, check_ins)

badges = generate_badges(lookup, check_ins)

print("No shows:", no_shows)
print("Crashers:", crashers)
print("Badges:", badges)