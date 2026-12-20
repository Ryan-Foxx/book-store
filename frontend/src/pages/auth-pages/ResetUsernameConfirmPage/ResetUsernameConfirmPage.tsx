import { useState, type ChangeEvent, type FormEvent } from "react";
import { Link } from "react-router-dom";
import { HiOutlineCheckCircle, HiOutlineUser } from "react-icons/hi2";

function ResetUsernameConfirmPage() {
    const [newUsername, setNewUsername] = useState("");
    const [isSubmitted, setIsSubmitted] = useState(false);

    // Handle username input changes
    const handleInputChange = (event: ChangeEvent<HTMLInputElement>) => {
        setNewUsername(event.target.value);
    };

    // Handle form submission
    const handleSubmit = (event: FormEvent<HTMLFormElement>) => {
        event.preventDefault();

        // Username reset confirmation logic will be added here
        setIsSubmitted(true);
    };

    return (
        <main className="font-DanaRegular relative flex min-h-screen w-full items-center justify-center overflow-hidden bg-slate-50 p-4 text-slate-800 selection:bg-amber-500/20 selection:text-amber-700 sm:p-6">
            {/* Background soft glow elements */}
            <div className="pointer-events-none absolute top-0 right-1/4 h-95 w-95 rounded-full bg-amber-400/15 blur-[120px]" />
            <div className="pointer-events-none absolute bottom-0 left-1/4 h-95 w-95 rounded-full bg-orange-500/10 blur-[120px]" />

            <section className="relative z-10 mx-auto w-full max-w-md rounded-3xl border border-slate-200/90 bg-white/80 p-6 shadow-[0_20px_50px_rgba(0,0,0,0.06)] backdrop-blur-xl sm:p-9">
                <header className="mb-7 border-b border-slate-100 pb-4 text-center sm:text-right">
                    <h1 className="font-MorabbaBold text-2xl tracking-wide text-slate-900 sm:text-3xl">
                        تأیید بازیابی نام کاربری
                    </h1>

                    <p className="font-IRANYekanXMedium mt-2 text-sm leading-6 text-slate-500">
                        نام کاربری جدید خود را وارد کنید.
                    </p>
                </header>

                {!isSubmitted ? (
                    <form onSubmit={handleSubmit} className="space-y-5">
                        <div className="space-y-1.5">
                            <label
                                htmlFor="new_username"
                                className="font-IRANYekanXMedium block text-xs text-slate-700 sm:text-sm"
                            >
                                نام کاربری جدید{" "}
                                <span className="text-rose-500">*</span>
                            </label>

                            <div className="relative">
                                <HiOutlineUser className="pointer-events-none absolute top-1/2 right-3.5 h-5 w-5 -translate-y-1/2 text-slate-400" />

                                <input
                                    id="new_username"
                                    name="new_username"
                                    type="text"
                                    value={newUsername}
                                    onChange={handleInputChange}
                                    required
                                    autoComplete="username"
                                    placeholder="نام کاربری جدید را وارد کنید"
                                    className="font-DanaMedium w-full rounded-xl border border-slate-200 bg-white/50 py-3 pr-11 pl-4 text-sm text-slate-900 transition-all outline-none placeholder:text-slate-400 focus:border-amber-500 focus:ring-2 focus:ring-amber-500/20"
                                />
                            </div>

                            <p className="font-IRANYekanXMedium mt-1 text-xs leading-5 text-slate-400">
                                نام کاربری جدید را به‌صورت دقیق وارد کنید.
                            </p>
                        </div>

                        <button
                            type="submit"
                            className="font-IRANYekanXMedium w-full rounded-xl bg-linear-to-r from-amber-500 to-orange-600 py-3.5 text-sm font-bold text-white shadow-lg shadow-amber-500/20 transition-all hover:opacity-95 hover:shadow-amber-500/30 active:scale-[0.99] sm:text-base"
                        >
                            ثبت نام کاربری جدید
                        </button>
                    </form>
                ) : (
                    <div className="space-y-4 py-5 text-center">
                        <HiOutlineCheckCircle className="mx-auto h-14 w-14 text-emerald-500" />

                        <h2 className="font-MorabbaBold text-xl text-slate-900">
                            نام کاربری با موفقیت تغییر کرد
                        </h2>

                        <p className="font-IRANYekanXMedium text-xs leading-6 text-slate-500 sm:text-sm">
                            نام کاربری جدید شما با موفقیت ثبت شد. اکنون
                            می‌توانید با نام کاربری جدید وارد حساب کاربری خود
                            شوید.
                        </p>

                        <Link
                            to="/auth/login"
                            className="font-IRANYekanXMedium block w-full rounded-xl bg-slate-900 py-3 text-sm font-bold text-white transition-colors hover:bg-slate-800"
                        >
                            ورود به حساب کاربری
                        </Link>
                    </div>
                )}

                <div className="mt-7 border-t border-slate-100 pt-5 text-center">
                    <Link
                        to="/auth/login"
                        className="font-IRANYekanXMedium text-xs text-slate-500 transition-colors hover:text-amber-600 sm:text-sm"
                    >
                        بازگشت به صفحه ورود
                    </Link>
                </div>
            </section>
        </main>
    );
}
export default ResetUsernameConfirmPage;
