public class ContactSearch {
    public static List<Contact> searchForContacts(String LastName, String MailingPostalCode){
            List<Contact> contactlist = [Select Id,Name from Contact where 
                                         LastName =: lastname and 
                                         MailingPostalCode =: mailingpostalcode];
    
    	return contactlist;
    }


}