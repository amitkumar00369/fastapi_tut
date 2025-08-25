from fastapi import routing
# from views.user_view import UserView
from src.views.user_view import create_user,getUser,delete_User
router = routing.APIRouter() 


router.post("/register")(create_user)
router.get("/getAllUser")(getUser)
router.get("/deleteUser/{user_id}")(delete_User)
# router.get("/users")(userViews.get_all_users)
# router.get("/users/{user_id}")(userViews.get_user_by_id) 
# router.put("/users/{user_id}")(userViews.update_user)
# router.delete("/users/{user_id}")(userViews.delete_user)