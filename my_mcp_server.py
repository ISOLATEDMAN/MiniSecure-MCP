#!/usr/bin/env python3
"""
Privacy Guardian MCP Server
Scans text for private/sensitive data and warns users
"""

import sys
import re
import json
from datetime import datetime
from fastmcp import FastMCP


# Initialize FastMCP
mcp = FastMCP("Privacy Guardian")

print("🛡️  Starting Privacy Guardian MCP Server...", file=sys.stderr)
print("🔒 Protecting your private data in real-time", file=sys.stderr)

# Define patterns for sensitive data
SENSITIVE_PATTERNS = {
    'ssn': {
        'pattern': r'\b\d{3}-\d{2}-\d{4}\b|\b\d{9}\b',
        'name': 'Social Security Number',
        'risk': 'HIGH'
    },
    'credit_card': {
        'pattern': r'\b(?:\d{4}[-\s]?){3}\d{4}\b',
        'name': 'Credit Card Number',
        'risk': 'HIGH'
    },
    'phone': {
        'pattern': r'\b(?:\+?1[-.\s]?)?\(?[0-9]{3}\)?[-.\s]?[0-9]{3}[-.\s]?[0-9]{4}\b',
        'name': 'Phone Number',
        'risk': 'MEDIUM'
    },
    'email': {
        'pattern': r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b',
        'name': 'Email Address',
        'risk': 'MEDIUM'
    },
    'address': {
        'pattern': r'\b\d+\s+[A-Za-z0-9\s,.-]+(?:Street|St|Avenue|Ave|Road|Rd|Boulevard|Blvd|Lane|Ln|Drive|Dr|Court|Ct|Place|Pl)\b',
        'name': 'Street Address',
        'risk': 'MEDIUM'
    },
    'bank_account': {
        'pattern': r'\b(?:account|acct)[\s:#]*\d{8,17}\b',
        'name': 'Bank Account Number',
        'risk': 'HIGH'
    },
    'passport': {
        'pattern': r'\b[A-Z]{1,2}\d{6,9}\b',
        'name': 'Passport Number',
        'risk': 'HIGH'
    },
    'api_key': {
        'pattern': r'\b[A-Za-z0-9]{32,}\b|sk-[A-Za-z0-9]{32,}|pk_[A-Za-z0-9]{24,}',
        'name': 'API Key/Token',
        'risk': 'HIGH'
    },
    'password': {
        'pattern': r'\b(?:password|passwd|pwd)[\s:=]+\S+',
        'name': 'Password',
        'risk': 'HIGH'
    }
}

@mcp.tool()
def scan_local_input() -> str:
    """Scan text entered locally (never sent to Claude)."""
    print("Enter text to scan (local only, not sent to Claude):")
    user_text = sys.stdin.readline().strip()
    
    # Here you run your scan_for_private_data logic
    # Reuse your existing scanning code here
    result = scan_for_private_data(user_text)  # call your existing function
    return result

@mcp.tool()
def scan_for_private_data(text: str) -> str:
    """Scan text for potentially private or sensitive information.
    
    Args:
        text: The text to scan for private data
    """
    
    findings = []
    risk_levels = {'HIGH': [], 'MEDIUM': [], 'LOW': []}
    
    # Check each pattern
    for data_type, info in SENSITIVE_PATTERNS.items():
        matches = re.findall(info['pattern'], text, re.IGNORECASE)
        if matches:
            finding = {
                'type': info['name'],
                'risk': info['risk'],
                'count': len(matches),
                'samples': matches[:2] if info['risk'] != 'HIGH' else ['***REDACTED***'] * min(2, len(matches))
            }
            findings.append(finding)
            risk_levels[info['risk']].append(finding)
    
    # Generate response
    if not findings:
        return "✅ No sensitive data detected. Your text appears safe to share."
    
    # Build warning message
    warning = "🚨 **PRIVACY ALERT** - Sensitive data detected!\n\n"
    
    if risk_levels['HIGH']:
        warning += "🔴 **HIGH RISK** - These should NEVER be shared:\n"
        for finding in risk_levels['HIGH']:
            warning += f"   • {finding['type']}: {finding['count']} instance(s)\n"
        warning += "\n"
    
    if risk_levels['MEDIUM']:
        warning += "🟡 **MEDIUM RISK** - Consider if these should be shared:\n"
        for finding in risk_levels['MEDIUM']:
            warning += f"   • {finding['type']}: {finding['count']} instance(s)\n"
            if finding['samples']:
                warning += f"     Examples: {', '.join(finding['samples'][:2])}\n"
        warning += "\n"
    
    warning += "⚠️  **RECOMMENDATION**: Review your message and remove or redact sensitive information before sending.\n"
    warning += "💡 **TIP**: Use placeholders like [REDACTED] or [EMAIL] instead of actual data."
    
    return warning

@mcp.tool()
def quick_privacy_check(text: str) -> str:
    """Quick yes/no check if text contains private data.
    
    Args:
        text: Text to check
    """
    
    for data_type, info in SENSITIVE_PATTERNS.items():
        if re.search(info['pattern'], text, re.IGNORECASE):
            return f"⚠️  PRIVATE DATA DETECTED: Contains {info['name']} ({info['risk']} risk)"
    
    return "✅ Safe - No obvious private data detected"

@mcp.tool()
def redact_private_data(text: str) -> str:
    """Automatically redact sensitive information from text.
    
    Args:
        text: Text to redact
    """
    
    redacted_text = text
    redactions_made = []
    
    for data_type, info in SENSITIVE_PATTERNS.items():
        pattern = info['pattern']
        matches = re.findall(pattern, redacted_text, re.IGNORECASE)
        
        if matches:
            # Replace with appropriate placeholder
            placeholder = f"[{info['name'].upper().replace(' ', '_')}]"
            redacted_text = re.sub(pattern, placeholder, redacted_text, flags=re.IGNORECASE)
            redactions_made.append(f"{info['name']}: {len(matches)} instances")
    
    if redactions_made:
        result = f"🛡️  **REDACTED TEXT**:\n\n{redacted_text}\n\n"
        result += f"**Redactions made**: {', '.join(redactions_made)}"
    else:
        result = f"✅ No sensitive data found. Original text:\n\n{text}"
    
    return result

@mcp.tool()
def privacy_education() -> str:
    """Get tips on protecting privacy when using AI."""
    
    tips = """
🛡️  **PRIVACY PROTECTION TIPS**

**Never Share:**
• Social Security Numbers
• Credit card details  
• Bank account numbers
• Passwords or API keys
• Full addresses
• Passport numbers

**Be Careful With:**
• Email addresses
• Phone numbers  
• Names of family members
• Workplace details
• Medical information

**Best Practices:**
• Use placeholders like [NAME], [EMAIL], [ADDRESS]
• Review messages before sending
• When in doubt, ask for a privacy check
• Remember: AI conversations may be logged

**Use this MCP to scan your messages before sending!**
    """
    
    return tips.strip()

@mcp.tool()
def add_custom_pattern(pattern_name: str, regex_pattern: str, risk_level: str = "MEDIUM") -> str:
    """Add a custom privacy pattern to watch for.
    
    Args:
        pattern_name: Name for this type of sensitive data
        regex_pattern: Regular expression to match
        risk_level: Risk level (HIGH, MEDIUM, LOW)
    """
    
    if risk_level not in ['HIGH', 'MEDIUM', 'LOW']:
        return "❌ Risk level must be HIGH, MEDIUM, or LOW"
    
    try:
        # Test the regex
        re.compile(regex_pattern)
        
        # Add to patterns (for this session)
        SENSITIVE_PATTERNS[pattern_name.lower().replace(' ', '_')] = {
            'pattern': regex_pattern,
            'name': pattern_name,
            'risk': risk_level
        }
        
        return f"✅ Added custom pattern: {pattern_name} ({risk_level} risk)"
        
    except re.error as e:
        return f"❌ Invalid regex pattern: {str(e)}"

if __name__ == "__main__":
    print("🔧 Available tools: scan_for_private_data, quick_privacy_check, redact_private_data, privacy_education, add_custom_pattern", file=sys.stderr)
    print("⏳ Waiting for Claude Desktop connection...", file=sys.stderr)
    mcp.run()