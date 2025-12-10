from database.databaseConnection import database_config, cursor
from database.utility import checkAccountStatus, getAmount

#craeting class for transfer
class Transfer:
    def __init__(self):
        pass
    def transfer_amount(self, from_account_no:int, to_account_no:int, transfer_amount:float):
        try:
            # check account is exists or not
            if checkAccountStatus(account_no=from_account_no) and checkAccountStatus(account_no=to_account_no):
                # get current amount
                current_amount = getAmount(account_no=from_account_no)
                # check sufficient balance
                if current_amount >= transfer_amount:
                    #deduct amount from current amount
                    updated_amount = current_amount - transfer_amount
                    # update amount in database for from_account_no
                    update_amount_query = "UPDATE USERS SET AMOUNT = %s WHERE ACCOUNT_NUMBER = %s;"
                    cursor.execute(update_amount_query, (updated_amount, from_account_no))
                    # add amount to to_account_no
                    to_account_current_amount = getAmount(account_no=to_account_no)
                    to_account_updated_amount = to_account_current_amount + transfer_amount
                    cursor.execute(update_amount_query, (to_account_updated_amount, to_account_no))
                    # insert transfer transaction in transactions table for from_account_no
                    insert_transaction_query = "INSERT INTO TRANSACTIONS (ACCOUNT_NUMBER, TRANSACTION_TYPE, AMOUNT) VALUES (%s, %s, %s);"
                    cursor.execute(insert_transaction_query, (from_account_no, "withdraw(transfer)", transfer_amount))
                    cursor.execute(insert_transaction_query, (to_account_no, "deposite(transfer)", transfer_amount))
                    database_config.commit()
                    return "Transfer successful!"
                else:
                    return "Insufficient balance!"
            else:
                return "Account does not exist!"
        except Exception as e:
            return f"Something wrong in database/transfer.transfer_amount: {e}"
        

