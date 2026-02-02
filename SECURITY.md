# Security Policy

## Supported Versions

| Version | Supported          |
|---------|--------------------|
| 1.2.x   | :white_check_mark: |
| 1.1.x   | :white_check_mark: |
| 1.0.x   | :x:                |

## Reporting a Vulnerability

For security concerns, please open an issue on GitLab: https://gitlab.com/user4302_Projects/coding/python/sort-into-folders-of-x/-/issues

Please include:
- Detailed description of the vulnerability
- Steps to reproduce the issue
- Potential impact assessment
- Any suggested fixes (if available)

We will acknowledge receipt within 48 hours and provide a response within 7 days.

## Security Best Practices

This application follows these security practices:

### File System Access
- Only accesses user-specified directories
- Validates all input paths before processing
- Uses safe file operations with proper error handling
- No automatic execution of files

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
