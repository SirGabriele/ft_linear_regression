# Paths names
TRAINING_FILE = train.py
PREDICT_FILE = predict.py
PRECISION_FILE = precision.py
SHARED_VALUES_FILE = training_results.json
REQUIREMENTS_FILE = requirements.txt
VENV_DIR = venv

# Executable
PYTHON_VERSION = python3.10
VENV_EXEC = $(VENV_DIR)/bin/$(PYTHON_VERSION)

# Rules
all: train

venv:
	@if [ ! -d $(VENV_DIR) ]; then \
		$(PYTHON_VERSION) -m venv $(VENV_DIR); \
		$(VENV_EXEC) -m pip install --upgrade pip; \
		$(VENV_EXEC) -m pip install -r $(REQUIREMENTS_FILE); \
	fi

train: venv
	$(VENV_EXEC) $(TRAINING_FILE)

predict: venv
	$(VENV_EXEC) $(PREDICT_FILE)

precision: venv
	$(VENV_EXEC) $(PRECISION_FILE)

clean:
	rm -rf $(SHARED_VALUES_FILE)

fclean:
	rm -rf __pycache__ $(VENV_DIR) $(SHARED_VALUES_FILE)

re: fclean all

.PHONY: all venv run clean fclean re