# Logging Basics (logging module)

# This is used in:
# backend development
# APIs
# production applications
# debugging real systems


# Many People Use: 
# print("Error happened")
# for debugging.

# This is okay for learning ✔

# But in real applications:
# we need proper records
# timestamps
# error levels
# saved logs

# That’s where: logging comes in.


# Definition: Logging is the process of recording program events, errors, and messages for debugging and monitoring.

# Simple Understanding
# Instead of: print()
# Professionals use: logging 


# Basic Example
# import logging
# logging.warning("This is warning")


# Output: WARNING:root:This is warning

# Parts of Output
# WARNING   → log level
# root      → logger name
# message   → actual message


# Log Levels (IMPORTANT)
# Level	            Meaning
# DEBUG	        detailed debugging
# INFO	        normal information
# WARNING	    something suspicious
# ERROR	        error occurred
# CRITICAL	    serious failure


# Example
# import logging

# logging.debug("Debug message")
# logging.info("Info message")
# logging.warning("Warning message")
# logging.error("Error message")
# logging.critical("Critical message")


# Important
# By default:
# WARNING and above are shown

# So: debug/info may not appear


# Setting Log Level
# import logging
# logging.basicConfig(level=logging.DEBUG)
# logging.debug("Debugging started")

# ✅ Now debug messages appear.


# Why logging is better than print?
# print()	        logging
# temporary	        professional
# no levels	        log levels
# hard to manage	structured
# no timestamps	    supports timestamps


# Writing Logs to File
# import logging
# logging.basicConfig(filename="app.log", level=logging.INFO)
# logging.info("Program started")


# This creates: app.log
# with log messages inside.


# Real-World Usage
# Developers use logging to:
# track bugs
# monitor servers
# record API failures
# store crash details


# One-line Memory
# Logging is a professional way to track program events and errors.


