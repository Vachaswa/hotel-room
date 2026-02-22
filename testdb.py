from supabase import create_client

url = "https://xviewcbkdtogorfyuawe.supabase.co"
key = "sb_publishable_7CV6Pa5nli6rqmvPZmDJ2Q_pko7kqcf"

supabase = create_client(url, key)

data = supabase.table("properties").select("*").execute()

print(data)