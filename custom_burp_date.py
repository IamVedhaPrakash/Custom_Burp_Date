
# -*- coding: utf-8 -*-

from burp import IBurpExtender, IHttpListener
from javax.swing import JOptionPane
from java.text import SimpleDateFormat
from java.util import Locale
import re

class BurpExtender(IBurpExtender, IHttpListener):

    def registerExtenderCallbacks(self, callbacks):

        self._callbacks = callbacks
        self._helpers = callbacks.getHelpers()

        callbacks.setExtensionName("Custom Date + Target Time Sync")

        # Prompt user for date
        while True:

            date_input = JOptionPane.showInputDialog(
                None,
                "Enter the date to impose (DD-MM-YYYY):",
                "Burp Suite - Custom Date",
                JOptionPane.QUESTION_MESSAGE
            )

            if date_input is None:
                print("[-] Extension loading cancelled by user.")
                return

            date_input = date_input.strip()

            try:
                formatter = SimpleDateFormat(
                    "dd-MM-yyyy", Locale.ENGLISH
                )
                formatter.setLenient(False)

                parsed_date = formatter.parse(date_input)

                # Ensure the entire input was valid
                if formatter.format(parsed_date) != date_input:
                    raise ValueError("Invalid date")

                output_formatter = SimpleDateFormat(
                    "EEE, dd MMM yyyy", Locale.US
                )

                self.FIXED_DATE = output_formatter.format(parsed_date)
                break

            except:
                JOptionPane.showMessageDialog(
                    None,
                    "Invalid date!\nPlease enter DD-MM-YYYY.",
                    "Invalid Date",
                    JOptionPane.ERROR_MESSAGE
                )

        callbacks.registerHttpListener(self)

        print("[+] Custom Date extension loaded")
        print("[+] Imposed Date: " + self.FIXED_DATE)

    def processHttpMessage(self, toolFlag, messageIsRequest, messageInfo):

        # Modify responses from all Burp tools
        if messageIsRequest:
            return

        response = messageInfo.getResponse()

        if response is None:
            return

        analyzed = self._helpers.analyzeResponse(response)

        headers = analyzed.getHeaders()
        body = response[analyzed.getBodyOffset():]

        new_headers = []
        found_date = False

        time_regex = re.compile(
            r"\d{2}:\d{2}:\d{2}\s+GMT",
            re.IGNORECASE
        )

        for h in headers:

            if h.lower().startswith("date:"):

                found_date = True

                match = time_regex.search(h)

                if match:

                    server_time = match.group(0)

                    new_headers.append(
                        "Date: %s %s" %
                        (self.FIXED_DATE, server_time)
                    )

                else:
                    # Preserve malformed Date headers rather than
                    # inventing a target-server time.
                    new_headers.append(h)

            else:
                new_headers.append(h)

        # Do not invent a Date header if the server omitted it.
        if not found_date:
            return

        new_response = self._helpers.buildHttpMessage(
            new_headers,
            body
        )

        messageInfo.setResponse(new_response)