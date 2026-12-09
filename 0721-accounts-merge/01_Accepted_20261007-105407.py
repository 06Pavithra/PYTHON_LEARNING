class Solution(object):
    def accountsMerge(self, accounts):
        """
        :type accounts: List[List[str]]
        :rtype: List[List[str]]
        """

        # email -> unique id
        email_id = {}

        # email -> account name
        email_name = {}

        id_count = 0

        # Assign an ID to every unique email
        for account in accounts:
            name = account[0]

            for email in account[1:]:
                if email not in email_id:
                    email_id[email] = id_count
                    email_name[email] = name
                    id_count += 1

        # Union-Find
        parent = list(range(id_count))

        def find(x):
            if parent[x] != x:
                parent[x] = find(parent[x])
            return parent[x]

        def union(a, b):
            root_a = find(a)
            root_b = find(b)

            if root_a != root_b:
                parent[root_b] = root_a

        # Connect emails belonging to the same account
        for account in accounts:
            first_email = email_id[account[1]]

            for email in account[2:]:
                union(first_email, email_id[email])

        # Group emails by their root
        groups = {}

        for email in email_id:
            root = find(email_id[email])

            if root not in groups:
                groups[root] = []

            groups[root].append(email)

        # Build result
        result = []

        for emails in groups.values():
            emails.sort()

            name = email_name[emails[0]]

            result.append([name] + emails)

        return result
