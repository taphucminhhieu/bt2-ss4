# from fastapi import FastAPI
# app = FastAPI()
# orders = [
#     {"id": 1, "customer_name": "Nguyễn Văn An",
#         "total": 250000, "status": "pending"},
#     {"id": 2, "customer_name": "Trần Thị Bình",
#         "total": 500000, "status": "paid"},
#     {"id": 3, "customer_name": "Lê Văn Cường",
#         "total": 150000, "status": "cancelled"},
#     {"id": 4, "customer_name": "Phạm Thị Dung",
#         "total": 320000, "status": "pending"}
# ]


# @app.get("/orders/status/{status}")
# def get_orders_by_status(status: str):
#     return orders


# phân tích :
# endpoint hiện tại đang thiếu GET
# Path Parameter hiện tại là gọi status ra nhưng không để làm gì cả mà xét mỗi str
# khi gọi /orders/status/pending thì return cần trả về những order chứa status pending mà hiện tại code ban đầu đang ko có
# tất cả là do {status} trong URL nó là đang lấy những trạng thái chứa status pending mà lại trả về cả list thì đương nhiên sẽ lỗi
# dòng return

# sửa
from fastapi import FastAPI
app = FastAPI()
orders = [
    {"id": 1, "customer_name": "Nguyễn Văn An",
        "total": 250000, "status": "pending"},
    {"id": 2, "customer_name": "Trần Thị Bình",
        "total": 500000, "status": "paid"},
    {"id": 3, "customer_name": "Lê Văn Cường",
        "total": 150000, "status": "cancelled"},
    {"id": 4, "customer_name": "Phạm Thị Dung",
        "total": 320000, "status": "pending"}
]


@app.get("/orders/status/{status}")
def get_orders_by_status(status: str):
    list_pending = []
    for sta in orders:
        if sta['status'] == status:
            list_pending.append(sta)

    if not list_pending:
        return {"message": f"KHông thấy đơn hàng có trạng thái {status}"}

    return list_pending
