from fastapi import FastAPI
from app.routers import products , user ,orders ,login,logout,register,cart
from fastapi.middleware.cors import CORSMiddleware


# Mount the static directory

app = FastAPI()

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Replace "*" with your frontend URL in production
    allow_credentials=True,
    allow_methods=["*"],  # Allow all HTTP methods
    allow_headers=["*"],  # Allow all headers
)


 
app.include_router(login.router)  # This includes the login routerapp.include_router(products.router)
app.include_router(user.router)
app.include_router(products.router)
app.include_router(orders.router)
app.include_router(logout.router)   # Include routers
app.include_router(register.router)
app.include_router(cart.router)

if __name__ == "__main__":
    import uvicorn
    uvicorn.run()