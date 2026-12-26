"""Re-form the shoulders around the reversed outlet pairs. Retain the throttle datum."""
from bank_core import *
from breather_intake import distributor
if __name__=='__main__':
    distributor(bank_x)
    adapt('GABreatheBox','Box','Revised air distributor and four stubs','GA bank intake')
    save_study('BankIntake',.045,check_fit)
