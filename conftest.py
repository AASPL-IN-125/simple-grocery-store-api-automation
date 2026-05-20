    
import os
import logging
from datetime import datetime

def pytest_configure(config):
    report_dir = r"D:\Automation\API_auto_project\simple-grocery-store-api\reports"
    os.makedirs(report_dir, exist_ok=True)

    timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
    report_file = os.path.join(report_dir, f"report_{timestamp}.html")

    config.option.htmlpath = report_file
    config.option.self_contained_html = True

    # configure logging
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s - %(levelname)s - %(message)s"
    )






# import os
# import logging
# from datetime import datetime

# def pytest_configure(config):

#     report_dir = r"D:\Automation\simple-grocery-store-api\reports"
#     os.makedirs(report_dir, exist_ok=True)

#     timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")

#     report_file = os.path.join(
#         report_dir,
#         f"report_{timestamp}.html"
#     )

#     config.option.htmlpath = report_file
#     config.option.self_contained_html = True

#     log_file = os.path.join(
#         report_dir,
#         f"execution_{timestamp}.log"
#     )

#     logging.basicConfig(
#         level=logging.INFO,
#         format="%(asctime)s - %(levelname)s - %(message)s",
#         handlers=[
#             logging.FileHandler(log_file),
#             logging.StreamHandler()
#         ]
#     )
    
