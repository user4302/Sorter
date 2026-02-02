# Security Policy

## Supported Versions

| Version | Supported          |
|---------|--------------------|
| 1.6.x   | :white_check_mark: |
| < 1.6   | :x:                |

## Reporting a Vulnerability

For security concerns, please open an issue on GitLab: https://gitlab.com/user4302_Projects/coding/python/sort-into-folders-of-x/-/issues

Please include:
- Description of the vulnerability
- Steps to reproduce
- Potential impact
- Any suggested fixes

We will respond within 48 hours and provide a timeline for addressing the issue.

## Security Best Practices

- The application only accesses files in user-specified directories
- No network connections are made
- No sensitive data is collected or transmitted
- File operations use standard Python libraries with proper error handling

### Input Validation
- Validates all user inputs for paths and numeric values
- Sanitizes file paths to prevent directory traversal
- Limits file counts to prevent resource exhaustion

### Error Handling
- Graceful handling of file system errors
- No exposure of sensitive system information
- Secure logging without sensitive data

## Private Data

This application:
- Does not collect or transmit personal data
- Does not access files outside specified directories
- Does not make network connections
- Stores no persistent user data

## Vulnerability Response

When a vulnerability is reported:

1. **Immediate Assessment**: Evaluate severity and impact
2. **Patch Development**: Create fix within 7 days for critical issues
3. **Testing**: Thoroughly test the fix
4. **Release**: Publish security update
5. **Disclosure**: Coordinate responsible disclosure

## Security Features

- Input validation and sanitization
- Safe file operations with proper permissions
- Error handling that doesn't expose system details
- No external dependencies that could introduce vulnerabilities
- Cross-platform compatible security practices

## Questions

For security-related questions, please open an issue on GitLab: https://gitlab.com/user4302_Projects/coding/python/sort-into-folders-of-x/-/issues

No email or direct messaging support is available.
