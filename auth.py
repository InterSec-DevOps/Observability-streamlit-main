import streamlit as st
import ldap3
import yaml
from yaml.loader import SafeLoader


with open('config/config.yaml') as file:
    config = yaml.load(file, Loader=SafeLoader)


class ActiveDirectoryAuthBackend(object):
    def __init__(self, username, password):
        self.username = username
        self.password = password

    def authenticate(self):
        ad_ldap_url = f'''ldap://{config['ActiveDirectory']['ldap_server']}:{config['ActiveDirectory']['ldap_port']}'''
        ad_ldap_search_domain = config['ActiveDirectory']['ldap_search_domain']
        ad_admins = config['ActiveDirectory']['ldap_ad_admins']
        try:
            if len(self.password) == 0:
                return None
            server = ldap3.Server(ad_ldap_url)
            connect = ldap3.Connection(
                server,
                user='%s@homeoffice.wal-mart.com' % self.username,
                password=self.password, raise_exceptions=True
                )
            authenticated = connect.bind()
            connect.search(
                ad_ldap_search_domain,
                '(sAMAccountName=%s)' % self.username,
                attributes=['displayName', 'title', 'department', 'memberOf',
                            'mail'])
            # print(connect.result)
            result = connect.response[0]['attributes']
            result['Authenticated'] = authenticated
            result['admin'] = True if self.username in ad_admins else False
            st.success("Authentication successful!")
            connect.unbind()
            return result
        except Exception as e:
             st.error("Authentication failed. Please check your credentials.")
             print(e)


def main():
    st.title('Observability Streamlit AD Authentication')
    #Get user credendentials from input fields
    username = st.text_input("Username")
    password = st.text_input("Password", type="password")
    ActiveDirectoryAuthBackend(username, password).authenticate()


if __name__ == "__main__":
    main()