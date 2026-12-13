UNFOLD = {
    "SIDEBAR": {
        "show_search": True,
        "show_all_applications": True,
        "navigation": [
            {
                "title": "Dashboard",
                "items": [
                    {
                        "title": "Dashboard",
                        "icon": "dashboard",
                        "link": "/admin/",
                    },
                ],
            },
            {
                "title": "Accounts",
                "collapsible": True,
                "items": [
                    {
                        "title": "Users",
                        "icon": "people",
                        "link": "/admin/accounts/user/",
                    },
                    {
                        "title": "Profile",
                        "icon": "person",
                        "link": "/admin/accounts/profile/",
                    },
                    {
                        "title": "Addresses",
                        "icon": "location_on",
                        "link": "/admin/accounts/address/",
                    },
                ],
            },
        ],
    },
}