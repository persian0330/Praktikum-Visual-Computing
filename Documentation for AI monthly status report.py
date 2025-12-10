# Databricks notebook source
# MAGIC %md
# MAGIC # User Guide: Generating Monthly Repair & AI Monthly Status Reports
# MAGIC
# MAGIC ## 1. Environment
# MAGIC - **Platform:** Databricks
# MAGIC - **Cluster:** BA&PE Shared 15.4 LTS
# MAGIC - **Data Sources:**  
# MAGIC   - `prod.silver.planb_work_orders` for monthly_repair_scrap_data
# MAGIC   - `prod.gold.stock_count_snapshot_row_levels` for monthly_status_AI
# MAGIC - **Scripts Locations:** 
# MAGIC      ```
# MAGIC     edw-portal-dbx-etl/project/KE_monthly_status_report/, at branch "BI-141-Monthly-Status"
# MAGIC     ```
# MAGIC ---
# MAGIC
# MAGIC ## 2. Generating the Repair & Scrap Report
# MAGIC **Notebook:** `monthly_repair_scrap_data`
# MAGIC
# MAGIC ### Steps
# MAGIC 1. Open the notebook in **Databricks**.  
# MAGIC 2. Provide the following widget parameters:  
# MAGIC    - `start_date` (format: `YYYY-MM-DD`, e.g. 2025-08-01)  
# MAGIC    - `end_date` (format: `YYYY-MM-DD`, e.g. 2025-09-01)  
# MAGIC    - `carrier_code` (e.g., `AI` or `KE`)  
# MAGIC 3. Run **all cells** in the notebook.  
# MAGIC 4. The notebook will:  
# MAGIC    - Query the latest work orders from `prod.silver.planb_work_orders`.  
# MAGIC    - Filter by carrier and date range.  
# MAGIC    - Export the result as an **Excel file**:  
# MAGIC      ```
# MAGIC      AI_repairs_{start_date}.xlsx
# MAGIC      ```
# MAGIC
# MAGIC ---
# MAGIC
# MAGIC ## 3. Generating the AI Monthly Status Report
# MAGIC **Notebook:** `monthly_status_AI`
# MAGIC
# MAGIC ### Steps
# MAGIC 1. Ensure the corresponding repair report from Step 2 has already been generated at same folder  
# MAGIC    (e.g., `AI_repairs_{start_date}.xlsx`).  
# MAGIC 2. Open the notebook in **Databricks**.  
# MAGIC 3. Provide the following widget parameters:  
# MAGIC    - `start_date` (format: `YYYY-MM-DD`, e.g. 2025-08-01)  
# MAGIC    - `environment` (e.g., `prod`)  
# MAGIC    *(Carrier code is fixed as `AI` for this script.)*  
# MAGIC 4. Run **all cells** in the notebook.  
# MAGIC 5. The notebook will:  
# MAGIC    - Load the generated repair Excel file.  
# MAGIC    - Calculate Date Range Based on Start Date (using **start_date - 14** days as start range for AI)
# MAGIC    - Query stock snapshot data from `{environment}.gold.stock_count_snapshot_row_levels`. Identify the most frequent snapshot hour, fill missing days if needed. (Prioritize the time that exists every day. If it does not exist, choose the time that appears most frequently and use other times to fill the **number of days in the month + 14**)
# MAGIC    - Merge repair data with stock snapshots, update:
# MAGIC      - status
# MAGIC      - network
# MAGIC      - UldGroup
# MAGIC      - if the ULD type is not in AI's CCS list, we include only AI R7, and R9 units
# MAGIC      - Exclude UNS Records (for **unservicable days > count of days in this month**)
# MAGIC      - Exclude Repair Records (Find ULDs in df_stock that have been in the 'In Repair' state for **more than 14 days**, and only keep records on 15th day and later as df_repair. These records must be after start_date day.)
# MAGIC    - Create summary statistics
# MAGIC
# MAGIC 6. The processed data can be exported locally or uploaded to SharePoint "Reporting_Automation/Documents/5_output/5_Monthly Status Report/AI", both as
# MAGIC     ```
# MAGIC      AIresult_{day}{month}{year}.xlsx
# MAGIC      ```
# MAGIC
# MAGIC ## 4. Notes
# MAGIC - Ensure that the **repair report is generated first** before running the AI status notebook.  
# MAGIC - File naming convention is important (`AI_repairs_{start_date}.xlsx` must exist).  
# MAGIC - Same operations for KE monthly status report with same process (using monthly_status_KE).  
# MAGIC
