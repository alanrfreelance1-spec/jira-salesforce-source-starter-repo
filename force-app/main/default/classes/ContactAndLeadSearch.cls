public class ContactAndLeadSearch {
    
    public static list<list< sObject >> searchContactsAndLeads(String lastname){
        list<list< sObject >> ContactLeadList = [Find : lastname IN ALL FIelds
                                             Returning contact(name),
                                             lead (Name)];
        return ContactLeadList;
    }

}