#!/usr/bin/env python
# coding: utf-8

# In[2]:


get_ipython().run_line_magic('timeit', '[[i * 2 for i in range(1000)]]')


# In[3]:


get_ipython().run_cell_magic('timeit', '', 'res = []\nfor i in range(1000):\n    res.append(i *2)\n')


# Task 1 - Notebook vs Scripts
