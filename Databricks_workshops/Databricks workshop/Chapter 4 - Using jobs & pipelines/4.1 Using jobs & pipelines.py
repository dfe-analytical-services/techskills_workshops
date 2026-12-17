# Databricks notebook source
# /// script
# [tool.databricks.environment]
# environment_version = "6"
# ///
# DBTITLE 1,Introduction to Workflows
# MAGIC %md
# MAGIC
# MAGIC # Jobs & Pipelines
# MAGIC
# MAGIC This notebook covers how to build pipelines in Databricks and how to create "jobs" to run them.
# MAGIC
# MAGIC By the end, you should understand:
# MAGIC
# MAGIC 1. What jobs and pipelines are and where to find them in Databricks
# MAGIC 2. When jobs may (or may not) be helpful
# MAGIC 3. How to set up a pipeline and job using the Jobs & Pipelines interface
# MAGIC 4. How to monitor your job runs
# MAGIC
# MAGIC **Reference:** [DfE Analysts Guide - Databricks Workflows](https://dfe-analytical-services.github.io/analysts-guide/ADA/databricks_workflows.html)

# COMMAND ----------

# MAGIC %md
# MAGIC
# MAGIC ## The Jobs & Pipelines area
# MAGIC
# MAGIC The Jobs & Pipelines page can be accessed from the left-hand sidebar in Databricks:
# MAGIC
# MAGIC ![./../../../images/jobs_location.png](././../../../images/jobs_location.png "./../../../images/jobs_location.png")
# MAGIC
# MAGIC The Jobs & Pipelines section of the Databricks platform provides functionality to build complex pipelines by chaining together multiple notebooks, scripts and/or SQL queries.
# MAGIC
# MAGIC We can use this functionality to build Reproducible Analytical Pipelines (RAP) that can be re-run with different parameters, with all inputs and outputs audited automatically. 
# MAGIC
# MAGIC Jobs can be set to run a pipeline on a schedule or a trigger you define, and can be setup to notify you or others when it succeeds or fails.
# MAGIC
# MAGIC ## Tasks and dependencies
# MAGIC
# MAGIC Each step in a job or pipeline is referred to as a task, and each task can have dependencies which are other tasks that must have run before it can run itself. 
# MAGIC
# MAGIC Tasks are usually scripts or notebooks which can be stored either in your Databricks Workspace area, or (preferably) in a Git repository. 
# MAGIC
# MAGIC Below is an example of a job with two tasks. The last task will only run once the first has completed as it is dependant on that one (denoted by the arrow on the diagram).
# MAGIC
# MAGIC ![./../../../images/jobs_tasks.png](././../../../images/jobs_tasks.png "./../../../images/jobs_tasks.png")

# COMMAND ----------

# MAGIC %md
# MAGIC ## Benefits and drawbacks of Databricks jobs
# MAGIC
# MAGIC There are some key benefits of jobs:
# MAGIC 1. They chain together tasks in a set order, which improves the reproducibility of the task and makes it easy to identify where a process has failed.
# MAGIC 2. Jobs can be scheduled, which both means that they can run automatically without user input and that they can be specified to run at less energy taxing times of the day.
# MAGIC 3. Jobs are essentially coded processes, meaning that they can be stored in Git repositories, with changes recorded and migrated easily.
# MAGIC 4. Jobs enable you to build in an approval step to running a pipeline.
# MAGIC
# MAGIC There are also a few drawbacks to jobs:
# MAGIC 1. Once set up with a schedule, a job will run until a user instructs it to stop which means that energy and money might be wasted.
# MAGIC 2. Jobs are a more complex way of running notebooks and scripts, meaning that they add an extra layer of maintenance that might not be necessary.
# MAGIC 3. Code cannot be edited as a job runs.
# MAGIC 4. Jobs can give users a false sense of security; jobs can fail just like scripts, and just because a job has run successfully, it doens't always mean it did what it was supposed to.

# COMMAND ----------

# DBTITLE 1,Auditing
# MAGIC %md
# MAGIC ## Auditing a job or pipeline
# MAGIC
# MAGIC Each time a job or pipeline is run, Databricks audits:
# MAGIC - any input parameters,
# MAGIC - all outputs,
# MAGIC - the success or failure of each task,
# MAGIC - when it was run and who by.
# MAGIC
# MAGIC You can view the details of a job run as in the screenshot below:
# MAGIC
# MAGIC ![./../../../images/jobs_synopsis.png](././../../../images/jobs_synopsis.png "./../../../images/jobs_synopsis.png")
# MAGIC
# MAGIC You can view the run history or a job too; this screenshot shows that the job we're looking at has only had one run, and it succeeded (it's green!):
# MAGIC
# MAGIC ![./../../../images/jobs_run_history.png](././../../../images/jobs_run_history.png "./../../../images/jobs_run_history.png")
# MAGIC
# MAGIC This makes the Jobs & Pipelines functionality a powerful debugging tool as you can refer back to results from previous job runs. 
# MAGIC
# MAGIC This means that if your pipeline fails you can review the tasks that failed and troubleshoot the issue.
# MAGIC
# MAGIC For example, the below screenshot shows that the last run of this job failed, and it failed at the "Broken_Notebook" task. The last successful run occurred before this faulty notebook was added to the pipeline.
# MAGIC
# MAGIC ![./../../../images/jobs_fail_history.png](././../../../images/jobs_fail_history.png "./../../../images/jobs_fail_history.png")
# MAGIC
# MAGIC We can step into the specific task that failed and see the relevant error message(s); here it's telling us that a line of code wasn't using the correct syntax so it caused an error:
# MAGIC
# MAGIC ![./../../../images/jobs_failure.png](././../../../images/jobs_failure.png "./../../../images/jobs_failure.png")
# MAGIC
# MAGIC Jobs and pipelines that fail allow you to repair them once you have found and fixed the issue, without having to re-run the whole pipeline from scratch; they pick up from the point where the job failed.

# COMMAND ----------

# DBTITLE 1,Building a Workflow in the UI
# MAGIC %md
# MAGIC
# MAGIC ## How to build a pipeline and set up a job
# MAGIC
# MAGIC We've created a few notebooks which you can find in the `jobs and pipelines notebooks` folder.
# MAGIC
# MAGIC We will use these notebooks as tasks from which to build a pipeline, and we'll set up a job to run this pipeline.
# MAGIC
# MAGIC Once set up, the pipeline will take a catalog as a parameter and will:
# MAGIC
# MAGIC  - **Notebook 01 - Create schema if not exist**: Create a schema called 'shared' if it doesn't already exist in the specified catalog
# MAGIC  - **Notebook 02 - Create table if not exist**: Create a table called 'shared_table_runs' if it doesn't already exist in that schema
# MAGIC  - **Notebook 03 - Insert data**: Insert a row into the table, containing the name of the current user and the time the row was inserted
# MAGIC  - **Notebook 04 - Select from table**: Select all the rows from the table and display them 
# MAGIC
# MAGIC Have a look over all of the notebooks in the `jobs and pipelines notebooks` folder before we go any further and familiarise yourself with their contents.
# MAGIC
# MAGIC ### Create a new job
# MAGIC
# MAGIC Follow these steps to create a job:
# MAGIC
# MAGIC 1. Right click on **Jobs & Pipelines** in the left sidebar and click "Open in a new window".
# MAGIC
# MAGIC 2. Click the blue **Create** button on the right-hand side and then **Job**:
# MAGIC
# MAGIC     ![./../../../images/jobs_creation.png](././../../../images/jobs_creation.png)
# MAGIC
# MAGIC 3. You will then be presented with a page titled "New Job [timestamp]" which you should edit to name the job "test_job_[your name]":
# MAGIC
# MAGIC     ![./../../../images/jobs_add_task.png](././../../../images/jobs_add_task.png "./../../../images/jobs_add_task.png")
# MAGIC
# MAGIC #### Job details
# MAGIC
# MAGIC The **Job details** panel on the right allows you to configure job-level schedules and triggers, job parameters which will be accessible to all tasks in the job, email notifications for successful / failed runs, and permissions on who can access and run the job. 
# MAGIC
# MAGIC You can also add tags and descriptions to your job to help you keep track of them. 
# MAGIC
# MAGIC ### Defining tasks
# MAGIC
# MAGIC Now we'll need to define the tasks that will make up our pipeline.
# MAGIC
# MAGIC It's generally a good idea to give each task a descriptive name, so for this job we'll just reuse the names of the notebooks for the task names. 
# MAGIC
# MAGIC Task names can't contain spaces, so we'll use underscores (`_`) instead.
# MAGIC
# MAGIC To add a task, on the **Tasks** tab, click **Notebook** under **Add your first task**:
# MAGIC
# MAGIC ![./../../../images/jobs_creation.png](././../../../images/DatabricksWorkshop/first_task.png)
# MAGIC
# MAGIC #### Task 1: Create schema if not exist
# MAGIC
# MAGIC Name the first task `create_schema_if_not_exist`. 
# MAGIC
# MAGIC You can leave the **Type** as "Notebook", but change the **Source** to "Git provider", then click the blue **Edit** link to the right:
# MAGIC
# MAGIC ![./../../../images/jobs_git_selection.png](././../../../images/jobs_git_selection.png "./../../../images/jobs_git_selection.png")
# MAGIC
# MAGIC ![./../../../images/jobs_git_configuration.png](././../../../images/jobs_git_configuration.png "./../../../images/jobs_git_configuration.png")
# MAGIC
# MAGIC In the 'Git information' box put the following settings and click **Confirm**:
# MAGIC
# MAGIC - Git repository URL: https://github.com/dfe-analytical-services/techskills_workshops
# MAGIC - Git provider: GitHub
# MAGIC - Git reference: Databricks_workshop (select "branch" in the dropdown on the right)
# MAGIC
# MAGIC This ensures that the job runs the code from this Git repository on the 'main' branch.
# MAGIC
# MAGIC Set the **Path** to `Databricks_workshops/Databricks workshop/Chapter 4 - Using jobs & pipelines/jobs and pipelines notebooks/01 - Create schema if not exist`
# MAGIC
# MAGIC Change the **Compute** to your personal cluster:
# MAGIC
# MAGIC ![./../../../images/jobs_cluster.png](././../../../images/jobs_cluster.png "./../../../images/jobs_cluster.png")
# MAGIC
# MAGIC Click the blue **Create task** button.
# MAGIC
# MAGIC #### Task 2: Create table if not exist
# MAGIC
# MAGIC Click the blue **+ Add task** button and choose **Notebook** to add the second task. 
# MAGIC
# MAGIC Notice that it has assumed that this task 'Depends on' the previous task. In this case this is what we want, although in a more complex job we may want to change the dependent task, or add others. This can be done through the **Depends on** field.
# MAGIC
# MAGIC For this task the settings should be the same as the previous task with the exception of the **Task name** and **Path** which should be as follows:
# MAGIC
# MAGIC - Task name: `create_table_if_not_exists`
# MAGIC - Path: `Databricks_workshops/Databricks workshop/Chapter 4 - Using jobs & pipelines/jobs and pipelines notebooks/02 - Create table if not exist`
# MAGIC
# MAGIC #### Task 3: Insert Data
# MAGIC
# MAGIC Repeat the steps to add a third task with the following task name and path (and all other settings the same as tasks 1 & 2):
# MAGIC
# MAGIC - Task name: `insert_data`
# MAGIC - Path: `Databricks_workshops/Databricks workshop/Chapter 4 - Using jobs & pipelines/jobs and pipelines notebooks/03 - Insert data`
# MAGIC
# MAGIC #### Task 4: Select from table
# MAGIC
# MAGIC Repeat the steps to add a fourth task with the following task name and path (and all other settings the same as tasks 1-3):
# MAGIC
# MAGIC - Task name: `select_from_table`
# MAGIC - Path: `Databricks_workshops/Databricks workshop/Chapter 4 - Using jobs & pipelines/jobs and pipelines notebooks/04 - Select from table`
# MAGIC
# MAGIC ### Setting job permissions
# MAGIC
# MAGIC This job will create a schema in your modelling area titled `shared`, however due to the way permissions work on Databricks the person to create the schema will become it's owner, meaning no one else can use it. 
# MAGIC
# MAGIC For this (and probably most) purposes we need anyone with access to the catalog to have the ability to use the schema that gets created, so the job will address this too by setting the owner to the *group* that manages the catalog.
# MAGIC
# MAGIC To do this we'll need to `ALTER` the `OWNER` to the name of the group that owns your team's catalog. One of the notebooks in our pipeline will do this, but we need to feed the job a parameter so that you can tell the noteboook the name of your group. 
# MAGIC
# MAGIC To find your group name, navigate to your team's catalog in the **Catalog Explorer** and then click the **Permissions** tab. 
# MAGIC
# MAGIC There should be a table with the headings **Principal**, **Privilege** and **Object**. 
# MAGIC
# MAGIC Copy the Principal name with "RWC" (which stands for Read / Write / Create permissions) in it:
# MAGIC
# MAGIC ![./../../../images/jobs_creation.png](././../../../images/DatabricksWorkshop/group_name.png "./../../../images/DatabricksWorkshop/group_name.png")
# MAGIC
# MAGIC Back on **Jobs & Pipelines**, click on **Edit permissions** in the job details panel under **Permissions**, paste in your group name to select it as a user, and give the group 'Can Manage' permissions:
# MAGIC
# MAGIC ![./../../../images/jobs_creation.png](././../../../images/DatabricksWorkshop/test_job_permissions.png)
# MAGIC
# MAGIC Finally, click **Add** > **Save**.
# MAGIC
# MAGIC ### Job parameters
# MAGIC
# MAGIC Click **Edit paramters** under **Job parameters** in the Job details panel.
# MAGIC
# MAGIC Add a parameter with a **Key** of "catalog" and a **Value** of the name of your team's catalog. 
# MAGIC
# MAGIC Add a second parameter with a **Key** of "owner_group", and a **Value** of the RWC group that manages that catalog. 
# MAGIC
# MAGIC **Note:** You'll need to add apostrophes around the values:
# MAGIC
# MAGIC ![./../../../images/jobs_creation.png](././../../../images/DatabricksWorkshop/job_parameters.png)
# MAGIC
# MAGIC As we've specified these as job parameters, they'll be accessible by all tasks in the job - you can check all of a task's parameters by clicking on the specific task and scrolling down to see its details.
# MAGIC
# MAGIC ### Setting up notifications
# MAGIC
# MAGIC Next, let's set up an email notification to tell us when the job has finished. 
# MAGIC
# MAGIC Click the **Add notifications** button under the **Job notifications** in the Job details panel.
# MAGIC
# MAGIC In the **Destination** box choose "Email address" and type in your email address.
# MAGIC
# MAGIC Ensure that the "Success" and "Failure" boxes are ticked then click **Save**: 
# MAGIC
# MAGIC ![./../../../images/jobs_task_notifications.png](././../../../images/jobs_task_notifications.png "./../../../images/jobs_task_notifications.png")
# MAGIC
# MAGIC You can also set notifications for individual tasks if you'd like to, by clicking on a task and then **+ Add** in the **Notifications** field.

# COMMAND ----------

# DBTITLE 1,Review workflow
# MAGIC %md
# MAGIC ## Running your job
# MAGIC
# MAGIC Now you've added all the notebooks as tasks your job should look similar to the one below:
# MAGIC
# MAGIC ![./../../../images/jobs_overview.png](././../../../images/jobs_overview.png "./../../../images/jobs_overview.png")
# MAGIC
# MAGIC Click the blue **Run now** button in the top right-hand corner of the page. 
# MAGIC
# MAGIC This will trigger a new run of the job and you'll likely get a pop-up in the top right corner with a link to **View run**. 
# MAGIC
# MAGIC Click the link to watch the job run.
# MAGIC
# MAGIC **Note:** To run the job your personal cluster must be running. If it isn't running when you click the **Run now** button your cluster will begin to start up automatically, however this may take a few minutes so will delay the running of the tasks.
# MAGIC
# MAGIC ### Reviewing the run
# MAGIC
# MAGIC Once the job has completed and (hopefully) succeeded running all the tasks, click on the **select_from_table** task box to view the notebook it ran and its outputs.
# MAGIC
# MAGIC This should output a table with the names and run-times of everyone that has built and run this job: 
# MAGIC
# MAGIC ![./../../../images/jobs_results.png](././../../../images/jobs_results.png "./../../../images/jobs_results.png")
# MAGIC
# MAGIC You've now set up a pipeline of tasks (notebooks, in this case) and a job to run your pipeline!

# COMMAND ----------

with open("Quiz Using Jobs & Pipelines.html", "r", encoding="utf-8") as f:
    html_content = f.read()
    displayHTML(html_content)

