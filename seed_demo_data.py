from app import get_db, init_db
from datetime import datetime

DEMO_TICKETS = [
    ("Rahul Sharma","rahul.sharma@example.com","Billing","High","Charged twice for the same order","I placed an order yesterday and noticed that the amount was deducted from my account twice. The order appears only once in my account. Please verify the duplicate transaction and help me get the extra amount refunded.","In Progress","Duplicate payment was verified and the refund request was escalated to the billing team."),
    ("Priya Reddy","priya.reddy@example.com","Account","High","Unable to reset account password","I forgot my account password and tried using the password reset option several times. I am not receiving the reset email even after checking my spam folder. Please help me regain access to my account.","Resolved","Password reset instructions were provided and the customer successfully regained account access."),
    ("Arjun Kumar","arjun.kumar@example.com","Order","Medium","Order status has not been updated","I placed an order three days ago, but the order status is still showing as processing. I would like to know whether the order has been shipped and when I can expect delivery.","In Progress","Order status was checked and the issue was forwarded to the order processing team."),
    ("Sneha Patel","sneha.patel@example.com","Delivery","High","Package has not arrived","My package was expected to arrive yesterday, but I have not received it yet. The tracking information has not changed since the package was dispatched. Please check the delivery status and provide an update.","Resolved","Delivery status was verified and the latest shipment information was provided to the customer."),
    ("Mohammed Ali","mohammed.ali@example.com","Account","Medium","Unable to update registered phone number","I recently changed my phone number and want to update it on my account. However, the verification process is failing when I try to enter the new number. Please help me update my account information.","Open","Awaiting additional verification from the customer."),
    ("Ananya Rao","ananya.rao@example.com","Billing","Medium","Refund has not been received","I returned my order several days ago and received confirmation that the refund was processed. However, the refunded amount has not appeared in my bank account yet. Please check the refund status and let me know when I can expect the amount.","In Progress","Refund status was checked and the payment team was contacted for further processing."),
    ("Kiran Verma","kiran.verma@example.com","Technical","Low","Application closes unexpectedly","The application closes automatically whenever I try to open the order history section. I have restarted the application and my device, but the issue continues. Please investigate this problem and provide a solution.","Open","Technical issue requires further investigation."),
    ("Neha Singh","neha.singh@example.com","Delivery","Medium","Received damaged package","I received my package today, but the outer packaging was damaged and the product inside has visible damage. Please let me know how I can request a replacement or return the damaged item.","Resolved","Replacement and return instructions were provided to the customer."),
    ("Rohit Mehta","rohit.mehta@example.com","Order","Low","Request to change delivery address","I recently placed an order but noticed that the delivery address is incorrect. The order has not been shipped yet. Please let me know if the delivery address can be updated before dispatch.","Open","Waiting to confirm whether the order has been dispatched."),
    ("Divya Nair","divya.nair@example.com","Other","Low","Feedback about customer support","I recently contacted customer support regarding an order issue and received helpful assistance. I would like to share my feedback about the experience and suggest providing clearer updates to customers while their issues are being resolved.","Resolved","Customer feedback was recorded and acknowledged.")
]

def seed():
    init_db()
    conn = get_db()
    conn.execute("DELETE FROM tickets")
    created_at = datetime.now().strftime("%Y-%m-%d %H:%M")
    conn.executemany(
        """INSERT INTO tickets
        (customer_name,email,category,priority,subject,description,status,resolution,created_at)
        VALUES (?,?,?,?,?,?,?,?,?)""",
        [ticket + (created_at,) for ticket in DEMO_TICKETS]
    )
    conn.commit()
    conn.close()
    print("10 demo customer-support tickets created successfully.")

if __name__ == "__main__":
    seed()
