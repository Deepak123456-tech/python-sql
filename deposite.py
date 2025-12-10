from database.databaseConnection import database_config, cursor
from database.utility import checkAccountStatus, getAmount

#creating class for withdraw
class Deposite:
    def __init__(self):
        pass
    def deposite_money(self, account_no:int, deposite_amount:float):
        try:
            # check account is exists or not
            if checkAccountStatus(account_no):
                # get current amount
                current_amount = getAmount(account_no)
                updated_amount = current_amount + deposite_amount

               
                # update amount in database
                update_amount_query = "UPDATE USERS SET AMOUNT = %s WHERE ACCOUNT_NUMBER = %s;"
                cursor.execute(update_amount_query, (updated_amount, account_no))
                    # insert withdraw transaction in transactions table
                insert_transaction_query = "INSERT INTO TRANSACTIONS (ACCOUNT_NUMBER, TRANSACTION_TYPE, AMOUNT) VALUES (%s, %s, %s);"
                cursor.execute(insert_transaction_query, (account_no, 'deposite', deposite_amount))
                database_config.commit()
                return "deposite successful! and current balance is {updated_amount}"
                
            else:
                return "Account does not exist!"
        except Exception as e:
            return f"Something wrong in database/withdraw.withdraw_amount: {e}"