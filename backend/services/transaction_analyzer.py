"""
Transaction Analysis Service
Analyzes financial transaction patterns for fraud indicators
"""

import re
from datetime import datetime, timedelta
from collections import defaultdict

class TransactionAnalyzer:
    """Analyze transaction patterns for fraud indicators"""
    
    def __init__(self):
        self.behavioral_flags = []
        self.anomalies = []
        self.risk_score = 0
    
    def analyze_transaction_pattern(self, transactions):
        """
        Analyze transaction patterns for suspicious behavior
        
        Args:
            transactions: List of transaction dictionaries with 'date', 'amount', 'type'
        """
        if not transactions or len(transactions) < 3:
            return {
                'anomalies': [],
                'flags': [],
                'risk_score': 0
            }
        
        self.behavioral_flags = []
        self.anomalies = []
        self.risk_score = 0
        
        # Convert amounts to numeric
        processed = self._process_transactions(transactions)
        if not processed:
            return {'anomalies': [], 'flags': [], 'risk_score': 0}
        
        # Run analysis checks
        self._check_sudden_high_deposits(processed)
        self._check_round_number_pattern(processed)
        self._check_structuring(processed)
        self._check_circular_funds(processed)
        self._check_dormant_activation(processed)
        self._check_end_month_spikes(processed)
        
        return {
            'anomalies': self.anomalies,
            'flags': self.behavioral_flags,
            'risk_score': self.risk_score
        }
    
    @staticmethod
    def _process_transactions(transactions):
        """Process and validate transaction data"""
        processed = []
        for trans in transactions:
            try:
                amount = float(str(trans.get('amount', 0)).replace(',', '').replace('₹', ''))
                processed.append({
                    'date': trans.get('date'),
                    'amount': amount,
                    'type': trans.get('type', 'unknown').lower(),
                    'description': trans.get('description', '')
                })
            except (ValueError, TypeError):
                continue
        return sorted(processed, key=lambda x: x['date'] if isinstance(x['date'], str) else '')
    
    def _check_sudden_high_deposits(self, transactions):
        """Check for sudden high-value deposits before loan application"""
        deposits = [t['amount'] for t in transactions if t['type'] == 'credit']
        if not deposits:
            return
        
        avg_deposit = sum(deposits) / len(deposits)
        
        for i, trans in enumerate(transactions):
            if trans['type'] == 'credit' and trans['amount'] > avg_deposit * 3:
                self.behavioral_flags.append({
                    'type': 'sudden_high_deposit',
                    'description': f"Unusually high deposit of ₹{trans['amount']:,.0f} (3x average)",
                    'severity': 'medium'
                })
                self.risk_score += 20
    
    def _check_round_number_pattern(self, transactions):
        """Detect artificial round-number manipulation patterns"""
        round_pattern_count = 0
        
        for trans in transactions:
            amount = trans['amount']
            # Check if amount is round (divisible by 1000, 10000, 100000, etc.)
            if amount % 1000 == 0 and amount >= 10000:
                round_pattern_count += 1
        
        round_percentage = (round_pattern_count / len(transactions)) * 100
        if round_percentage > 60:  # More than 60% round numbers is suspicious
            self.behavioral_flags.append({
                'type': 'round_number_manipulation',
                'description': f"{round_percentage:.0f}% of transactions are round numbers",
                'severity': 'medium'
            })
            self.risk_score += 15
    
    def _check_structuring(self, transactions):
        """Detect structuring pattern (multiple small deposits to avoid threshold)"""
        deposits_by_day = defaultdict(list)
        
        for trans in transactions:
            if trans['type'] == 'credit':
                day = trans['date'][:10] if isinstance(trans['date'], str) else str(trans['date'])
                deposits_by_day[day].append(trans['amount'])
        
        for day, amounts in deposits_by_day.items():
            if len(amounts) >= 3:  # Multiple deposits on same day
                total = sum(amounts)
                if all(50000 <= amt <= 100000 for amt in amounts):  # Just below threshold
                    self.behavioral_flags.append({
                        'type': 'structuring_detected',
                        'description': f"Multiple structured deposits on {day}: {len(amounts)} deposits totaling ₹{total:,.0f}",
                        'severity': 'high'
                    })
                    self.risk_score += 25
    
    def _check_circular_funds(self, transactions):
        """Detect circular fund movements"""
        # Simple check: deposits followed by withdrawals of similar amounts
        for i, trans in enumerate(transactions):
            if trans['type'] == 'credit' and i + 1 < len(transactions):
                next_trans = transactions[i + 1]
                if next_trans['type'] == 'debit':
                    # Within 10% of amount
                    if 0.9 * trans['amount'] <= next_trans['amount'] <= 1.1 * trans['amount']:
                        self.anomalies.append({
                            'type': 'circular_movement',
                            'description': f"Deposit of ₹{trans['amount']:,.0f} followed by similar withdrawal",
                            'severity': 'high'
                        })
                        self.risk_score += 20
    
    def _check_dormant_activation(self, transactions):
        """Detect dormant account suddenly becoming active"""
        if len(transactions) < 5:
            return
        
        # Check if first few transactions are small, then suddenly large
        initial_avg = sum(t['amount'] for t in transactions[:3]) / 3
        later_avg = sum(t['amount'] for t in transactions[3:]) / len(transactions[3:])
        
        if later_avg > initial_avg * 5:
            self.behavioral_flags.append({
                'type': 'dormant_activation',
                'description': f"Account activity increased {(later_avg/initial_avg):.1f}x",
                'severity': 'medium'
            })
            self.risk_score += 15
    
    def _check_end_month_spikes(self, transactions):
        """Detect artificial balance spikes at month-end"""
        end_month_deposits = 0
        
        for trans in transactions:
            try:
                if isinstance(trans['date'], str):
                    date_obj = datetime.strptime(trans['date'], '%Y-%m-%d')
                    day_of_month = date_obj.day
                    
                    # Check if deposit is between 25th-31st and then withdrawn
                    if 25 <= day_of_month <= 31 and trans['type'] == 'credit':
                        end_month_deposits += 1
            except (ValueError, TypeError):
                continue
        
        if end_month_deposits > len(transactions) * 0.3:  # More than 30% at month-end
            self.behavioral_flags.append({
                'type': 'month_end_spike',
                'description': f"Unusual concentration of deposits near month-end",
                'severity': 'low'
            })
            self.risk_score += 10
