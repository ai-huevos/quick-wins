# Task Completion Checklist

When completing any development task in this project, ensure:

## 1. Code Quality
- [ ] Type hints added to all new functions
- [ ] Spanish comments/docstrings for business logic
- [ ] No hardcoded values (use config/settings.py)
- [ ] Spanish error messages for validations

## 2. Testing
- [ ] Unit tests written for new business logic
- [ ] Run `python3 tests/verify_structure.py` to verify imports
- [ ] Run `python3 -m pytest` to ensure all tests pass

## 3. Integration Points
- [ ] If touching WhatsApp: Test with mock handler
- [ ] If touching Opera data: Use mock generator for testing
- [ ] If touching labor law: Validate against 48hr weekly limit

## 4. Documentation
- [ ] Update relevant docs/ if business rules change
- [ ] Add inline comments for complex calculations
- [ ] Update API documentation if routes added

## 5. Before Commit
- [ ] Remove debug print statements
- [ ] Check no sensitive data in code (API keys, passwords)
- [ ] Verify Spanish terminology consistency
- [ ] Test with sample Excel files if applicable