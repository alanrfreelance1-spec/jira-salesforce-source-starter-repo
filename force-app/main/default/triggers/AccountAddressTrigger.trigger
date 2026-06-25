trigger AccountAddressTrigger on Account (before insert, before update) {

    for(account add: Trigger.new){
        if(add.Match_billing_address__c == True)
        add.ShippingPostalCode = add.BillingPostalCode;
            
    }
        
}